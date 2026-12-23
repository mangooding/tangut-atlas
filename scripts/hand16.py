"""Read only the specified witness passages. Freeze the text, not the surrounding HTML."""
import argparse
import re
from collections import Counter
from hashlib import sha256
from pathlib import Path

from nucleus15 import U, check, read, chars
from contrary12 import sources
from revisit import inputs

# Hash the selected lists, so unrelated edits to navigation and page metadata are harmless.
def digest(lines):
    return sha256('\n'.join(lines).encode('utf8')).hexdigest()

def rows(html,n):
    table=html.split('<caption>Table '+str(n)+'.')[1].split('</table>')[0]
    for tr in re.findall(r'<tr[^>]*>(.*?)</tr>',table,re.S):
        row=[' '.join(re.sub('<[^>]+>','',c).split())
             for c in re.findall(r'<td[^>]*>(.*?)</td>',tr,re.S)]
        if row:yield row

def load(folder):
    def get(name):return (folder/('hand16'+name+'.html')).read_text('utf-8-sig')
    p=get('pro')
    assert '1021341' in p and 'Or.12380/1841' in p and 'Tang 35/1' in p
    spans=re.findall('<span class="Tangut"[^>]*>(.*?)</span>',p[p.index('Transcription based'):],re.S)
    assert len(spans)==741 and spans[6]=='《𗆧𗰖𗬻𘜼𘋥𘝿》'
    pre,main,end=spans[3:7],spans[7:735],spans[735:]
    assert '𘀗𘑨𘔁𘂶𗒹𗤒' in end[1] and '𘀗𘑨𗸃𘍂𗰗𘉋𗤒' in end[2]
    t=get('shan')
    assert 'K2:25, K2:90, K2:93, K2:94, K2:99, K2:280' in t and 'K2:12<' in t
    mantra=[(r[0],r[1].replace(' ',''),r[3].replace(' ','')) for r in rows(t,1)]
    columns=[r[1]for r in rows(t,2)]
    assert len(mantra)==17 and list(map(len,columns))==[16]*6
    assert [r[1] for r in mantra if r[0].startswith('hetu')]==['𗙕𗚓','𗙕𗯪']
    blue=get('blue').split('id="Post_3lcvnccw5ss2i"')[1]
    blue=blue[:blue.index('5/5</p>')]
    account=re.findall('<span class="tangut">([^<]*)</span>',blue)
    assert account[:3]==list('𗽁𗦴𗌙') and len(account)==6 and account[-1]=='𗀻'
    data=[
        ['hand16pro.html',digest(spans[3:]),'题序四段、正文七百二十八句、尾题及跋六段',
         'https://wikisource.org/w/index.php?oldid=1021341'],
        ['hand16shan.html',digest(['\t'.join(r)for r in mantra]+columns),'表一梵文与两组夏文、表二六列夏文',
         'https://www.babelstone.co.uk/Blog/2020/07/shanzuigou.html'],
        ['hand16blue.html',digest(account),'2024年12月9日五则中所引六段夏文，末段属拟释',
         'https://www.babelstone.co.uk/Bluesky/Tangut.html#Post_3lcvnccw5ss2i']]
    assert [r[1] for r in data]==[
        '6f36e32dce947f2a26d4b08bc939e133f134c79a9edb6e8f59e9406108890cc0',
        '2cc80ab7c4e2e5bf4d3dd4bb3e860147127cf54630f6a14ef701d971ec7da11d',
        'fa90c156ea896d0154a7fbe1d46741d59f1c27a7d91788b833bdf8c8702f6cbf']
    return data,pre,main,end,mantra,columns,account

def study(folder,save):
    meta,pre,main,end,mantra,columns,account=load(folder)
    check('hand16_sources','文件 所取文字散列 选段 出处',meta,save)
    g={r['字']:r['见组'] for r in read('gate15')}
    shape,rime,_,words,_=inputs(folder)
    snd,_=sources(folder)
    seeds={r['字']:r['改一段']for r in read('reduce15_seed')if r['改一段'] and r['他字可见数']=='0'}
    cases={r['字']for r in read('fifteenth')if r['级别']=='待证'}
    old=set('𗃗𗃱𗖵𗲾𗐾𘞈𗟓𗡱𗡶𘙰𗴮')
    roles={r['字']:r['件']for r in read('role15_at')}
    assert len(seeds)==355 and len(cases)==33
    focus=seeds.keys()|old|cases|roles.keys()|set('𘑨𘂶𘍂𗸃')
    assert len(main)==728 and all(len(a)==len(b) for a,b in zip(main[::2],main[1::2]))
    work=''.join(main)
    assert len(work)==5446 and work.count('□')==31 and len(set(work)&U)==1425
    assert not (set(work)&(cases|set('𘓦𘓧'))) and set(work)&old==set('𗡶𗖵𘙰')
    assert [i//2+1 for i,t in enumerate(main)if '𘙰'in t]==[89,205,247]
    assert main[388][7]==main[389][7]=='𗗟'
    assert columns[0][4:6]==columns[2][8:10]==columns[5][:2]=='𗼻𗖵'
    totals=[]
    hits=[]
    def graph(x):
        return 0x17000<=ord(x)<=0x187ff or 0x18d00<=ord(x)<=0x18dff
    def add(source,lines,kind,paired=False):
        kinds=set()
        n=missing=seen=0
        for j,t in enumerate(lines):
            place=str(j//2+1)+('上' if j%2==0 else '下')if paired else str(j+1)
            for i,x in enumerate([c for c in t if graph(c) or c=='□'],1):
                n+=1
                missing+=x=='□'
                if x not in U:continue
                seen+=1
                kinds.add(x)
                if x in focus:
                    hits.append([source,place,i,x,g[x],seeds.get(x,''),roles.get(x,''),int(x in old),int(x in cases)])
        totals.append([source,kind,n,missing,seen,len(kinds),len(kinds&seeds.keys()),
                       chars(kinds&old),chars(kinds&roles.keys()),chars(kinds&cases)])
    add('锦合辞题序',pre,'俄藏唐35/1合校录文，含补字')
    add('锦合辞正文',main,'1187刊本参英藏1841写本，所见不一概系年',True)
    add('锦合辞尾题跋',end,'初编年与刊年分列，不据追记定底本')
    add('山嘴沟缘起', [r[1]for r in mantra],'K2同手六纸合读，非K2:90单纸全存')
    add('居庸关缘起',[r[2]for r in mantra],'元代对校本')
    add('山嘴沟占察经',columns,'K2:12活字印本，取对读的六列')
    add('山嘴沟清单摘字',account[:3],'前三列所举三字，非连续')
    add('山嘴沟清单末两列',account[3:5],'另一手，疑字照空，不计所拟寸字')
    assert totals[1][6]==70 and all(not r[9]for r in totals)
    check('hand16','材料 限定 字格含方框 方框 谱内字次 谱内字种 独段出处种 逆见五组 前版重点件诸字 余三十三',totals,save)
    check('hand16_at','材料 联句或段列 格 字 四组 独段 前版重点件 逆见五组 余三十三',hits,save)
    # Every row belongs to a whole graph. Seeing it does not attest the fragment alone.
    solo=[]
    for a,t in sorted(seeds.items()):
        pos=[r[1]+'.'+str(r[2])for r in hits if r[0]=='锦合辞正文'and r[3]==a]
        elsewhere=list(dict.fromkeys(r[0]for r in hits if r[3]==a and r[0]!='锦合辞正文'))
        solo.append([a,t,len(t),g[a],work.count(a),' '.join(pos),' '.join(elsewhere)])
        assert len(pos)==work.count(a)
    assert sum(r[4]for r in solo)==204
    assert Counter(r[3]for r in solo if r[4])=={'碑':17,'珠':21,'':32}
    check('hand16_solo','字 独段 件数 四组 锦合辞正文次 正文联句格 另见',solo,save)
    # All unordered pairs interchanged between any two slots of one couplet.
    swap=[]
    for i,(a,b) in enumerate(zip(main[::2],main[1::2]),1):
        pairs=list(zip(a,b))
        for x,y in sorted(set(pairs)):
            if x not in U or y not in U or x>=y or (y,x)not in pairs:continue
            def loc(p,q):
                return ' '.join(str(k+1)for k,t in enumerate(pairs)if t==(p,q))
            related=' '.join(str(k+1)for k,t in enumerate(words)if t['word']in (x+y,y+x))
            swap.append([i,x,y,loc(x,y),loc(y,x),seeds.get(x,''),seeds.get(y,''),related])
    assert len(swap)==5 and len({r[0]for r in swap})==4
    assert [r[0]for r in swap if r[5]and r[6]]==[105]
    assert words[1485]['word']=='𗈶𘟤' and words[1485]['explanationCN']=='死生'
    check('hand16_cross','联 甲 乙 上甲下乙格 上乙下甲格 甲独段 乙独段 同词号',swap,save)
    # Reuse the published Sanskrit boundaries. No forced matches across uneven rows.
    cols=[]
    def fq(x):return ' '.join(sorted({v[21]+' '+v[27]+v[28] for v in rime[x] if v[27]in U and v[28]in U}))
    def compare(k,term,j,a,b):
        assert len(snd[a])==len(snd[b])==4 and all(snd[a]+snd[b])
        common=chars(set(shape[a])&set(shape[b]))
        cols.append([k,term,j,a,b,'/'.join(snd[a]),'/'.join(snd[b]),fq(a),fq(b),
                     int(snd[a]==snd[b]),common,seeds.get(a,''),seeds.get(b,'')])
    eligible=0
    for k,(term,first,late) in enumerate(mantra,1):
        if len(first)!=len(late):continue
        eligible+=len(first)
        for j,(a,b) in enumerate(zip(first,late),1):
            if a!=b:compare(k,term,j,a,b)
    assert eligible==35 and len(cols)==13 and sum(r[9]for r in cols)==2
    assert all(not r[10]for r in cols if r[9])
    compare('4与6','山嘴沟两处hetu',2,mantra[3][1][1],mantra[5][1][1])
    assert cols[-1][7:11]==['1.08.172 𘅇𗕾','1.08.213 𘅇𗕾',1,'']
    assert all(not(set(shape[x])&set(shape['𗅥']))for x in '𗚓𗯪')
    check('hand16_sound','表一段 梵文或范围 格 甲 乙 甲四栏 乙四栏 甲切 乙切 四栏同 共件 甲独段 乙独段',cols,save)
    print('Proverbs:',totals[1][2:],'positions:',len(hits),'cross:',len(swap),'sound:',len(cols))

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--inputs',type=Path,required=True)
    p.add_argument('--write',action='store_true')
    if not __debug__:p.error('Assertions required')
    args=p.parse_args()
    study(args.inputs,args.write)
