from align5 import *
import copy
def loc(z):return str(z['p'])+'·'+str(z['l'])+'·'+str(z['k']).zfill(3)
def link(z):return [z['p'],z['l'],z['k'],*[z[v]for v in 'hwgs']]
def edition():
    gs=copy.deepcopy(G);data={oldkey(g):g for g in gs}
    tagged=defaultdict(list)
    for j,t in enumerate(ll):
        k=t['old'];n=t['p']+1;m=t['k']
        if n==16 and m in (2,6,10,14,18):k='16.2.'+str((m-2)//4+1)
        if n==21 and m==8:k='21.1.4'
        if n==27 and m in (56,60,64):k='27.3.'+str((m-40)//4)
        if n==28 and m==4:k='28.1.1'
        tagged[k].append((j,t))
        if n==15 and m==68:tagged['15.4.3'].append((j,t))
        if n==21 and m==4:tagged['21.1.3'].append((j,t))
    wb={(z['p'],z['k']):z for z in ww}
    supply={'9.6.4':(47,52),'9.6.5':(47,57),'22.3.2':(34,205),'23.5.4':(35,119),'25.2.3':(36,56),'33.1.2':(58,48),'33.1.3':(58,53),'33.1.4':(58,61),'33.1.5':(40,83),'33.2.2':(58,41),'33.2.3':(58,45),'38.5.3':(61,24),'39.1.1':(61,41),'39.1.2':(61,44),'39.1.3':(61,48)}
    left={'32.6.2':('□𗅘𗬐','中、末两字试同“堪”“司”注。首字不明。'),'35.5.2':('𗇊𘁾□𗷲','对看“不敢不聽”“我聞此言”，第三字不明。'),'40.5.3':('𘋇𗕜','两形大小悬殊，暂参同书“法皷”的起首注音。'),'40.6.3':('𘋅□','首形比照“三”，下残形不补。')}
    fn={'14.4.4':'底本词栏空。俄藏第 31 页另有 𘂶𗿼，不移入本栏。','14.4.5':'底本词栏空。俄藏第 31 页有 𗗻𗘅 及注 𗸺𗃰。','30.4.1':'八瓣咒轮不作词条。图版保留内外两圈字形，尚未逐字确定。','9.5.1':'本页汉文题句无西夏文对应栏。','31.1.5':'对照稿在此分作两格，首字读作頃，原谱作負債。两个字的边界与释读存疑。','41.1.3':'分栏录仅收两大字，左侧据原稿暂留一字。','41.2.2':'底本分栏记录所收西夏词与俄藏第44页相同，左注沿用旧试读。','41.5.3':'图中词栏与汉字注音字数不等，汉义及左注空。','40.6.2':'原谱“他受用”上有“十”，录文与版面并存。','21.1.6':'底本可读“頭羊”，对照稿作“頑羊”，左注只录一字，不据此定音。','39.1.2':'俄藏录文作“送與房”，底本多“公”。','28.1.3':'汉文旧稿在炉字后读有鐵，待校。','9.6.5':'亢的写法近元。'}
    special=set(supply)|{'9.5.1','30.4.1'}
    assert not [k for k,g in data.items() if g['i'] and not tagged[k]and k not in special]
    mapping={};used=set()
    for k,g in data.items():
        v={z:g[z]for z in 'hwgs'};g['prior']=[v[z]for z in 'hwgs'];g['oldsrc']=g['src'];g['oldnote']=g.get('note','')
        g['note']='';g['src']='分栏校录';g['pins']=[];g['wit']=[];g['kinds']={};g['lids']=[]
        notes=[]
        if not g['i']:
            if g['oldsrc']=='西夏文序':
                line=next(x for x in P if x[1]==g['n']-1 and int(x[0][-3:])==g['c']-1)
                g['w']=line[4];g['src']='西夏文序';g['pins']=[line[0][-10:]];g['kinds']={'w':'录'}
            else:g['src']='汉文序';g['kinds']={'g':'初'}
            continue
        rows=tagged[k]
        for j,t in rows:
            g['lids'].append(j);used.add(j)
            for no in t['id'].values():g['pins'].append('p%04d_c%03d'%(t['p'],no))
        if len(rows)>1:notes.append('本格对应分栏稿的两条，按先后并列，中间加斜线。')
        if k in fn:notes.append(fn[k])
        supp=wb.get(supply.get(k))
        if supp:g['wit'].append(link(supp))
        for role in 'hwgs':
            raw='／'.join(t[role]for _,t in rows if t[role])
            if k in ['15.4.3','15.4.4','21.1.2','21.1.3'] and raw:
                a=2 if k.startswith('15')or role=='s'else 1
                raw=raw[:a]if k in ('15.4.3','21.1.2')else raw[a:]
                if role=='w':notes.append('据图分开原记录合写的两项，保留相同的原栏号。')
            if raw:tag='录'
            elif v[role]and role in 'hg':raw=v[role];tag='初'
            elif role=='w'and k in ('14.4.4','14.4.5'):tag='空'
            elif role=='s' and k in left:raw,comment=left[k];tag='拟';notes.append(comment)
            elif role in 'ws' and supp and supp[role]:raw=supp[role];tag='俄'
            elif v[role]and role in 'ws':raw=v[role];tag='试'
            else:tag='空'if not rows or any(t['head']for _,t in rows)or k=='41.5.3'else '缺'
            g[role]=raw;g['kinds'][role]=tag
        if k=='21.1.6':g['g']='頭羊';g['kinds']['g']='校'
        if k=='38.5.3':g['g']='遣將媒人';g['kinds']['g']='俄'
        for _,t in rows:
            for z in ww:
                if z['l'][1:]!=t['l'][1:]:continue
                if z['g'] and z['g']==t['g'] or z['w']and z['w']==t['w']and (len(z['w'])>1 or z['s']and z['s']==t['s']):
                    if link(z)not in g['wit']:g['wit'].append(link(z))
        if not rows:g['src']='异本参校' if supp else '原谱初录'
        g['note']=''.join(notes)
    assert len(used)==len(ll)
    return gs
if __name__=='__main__':
 gs=edition();print(len(gs))
 for i in 'hwgs':
    print(i,Counter(v['kinds'].get(i,'')for v in gs),sum(ts(v[i])for v in gs))
    print([(oldkey(v),v['g'])for v in gs if v['kinds'].get(i)=='缺'][:12])
 print('diff',sum(bool(v['wit'])for v in gs),sum('俄' in v['kinds'].values()for v in gs))
