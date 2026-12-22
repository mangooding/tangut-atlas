"""Alignment at fixed line/slot numbers, with West's practice sheet labels kept separate."""
from nucleus15 import U,read,check,chars,G,K,F,R,X,Y,Path,argparse
import re
from hashlib import sha256

SOURCES=[
('gold15.html','0fd0bd260eace870212f81820fdc38fdd9954cfe31b8e5398996728bda816562','https://www.babelstone.co.uk/Tangut/Golden-Guide.html'),
('hand15.html','21e6593210396cf2d681812a356d69cb00d83c154fa8b8a114a259a822be7809','https://babelstone.co.uk/Blog/2015/05/grains-of-gold.html'),
('seal15.html','a1603d40af169c113f1ad279f7d3e20a131c780e4d9b773a75a8de1148a6ebef','https://www.babelstone.co.uk/Twitter/Archive_2019.html'),
('ms15_1.txt','38b714eaf4c2ccc089c95290dc5d17b8d40e5c1e008b928dc51bfd415bf8df50','新集碎金置掌文_xīn jí suì jīn zhì zhǎng wén.txt'),
('ms15_2.txt','255f52d7d2f3a03749d25681047c55d366f5986541a391b5badf5e44cff99294','Question asked by the Dragon King of the Sea Sāgara-nāgarāja-paripṛcchā [T599].md')]
URL='https://github.com/tinbreaker/tangut-text/blob/820fe592c8c0b1512867c70e5c84395a042667f3/'
def study(path,save):
    files=[]
    meta=[]
    from urllib.parse import quote
    for f,digest,src in SOURCES:
        s=(path/f).read_text('utf-8-sig').strip()
        assert sha256(s.encode()).hexdigest()==digest,f
        files.append(s)
        meta.append([f,digest,src if src.startswith('https')else URL+quote(src)])
    check('hand15_sources','本地文件 规范散列 出处',meta,save)
    gold,hand,seals,tin,dragon=files
    a=[s.replace('　','')for s in re.findall('<span class="tangut big">(.*?)</span>',gold,re.S)]
    b=[s.replace('@','')for s in tin.splitlines()[3:103]]
    assert len(a)==len(b)==100 and all(len(v)==10 for v in a+b)
    west=''.join(a)
    other=''.join(b)
    diff=[[n,(n-1)//10+1,(n-1)%10+1,x,y]for n,(x,y)in enumerate(zip(west,other),1)if x!=y]
    check('hand15_diff','正文序 行 行内 魏安 另录',diff,save)
    segments=[]
    tables=hand[hand.index('>Pressmark<'):].split('</table>')[0]
    for row in re.findall('<tr>(.*?)</tr>',tables,re.S):
        fields=[re.sub(r'\s+',' ',re.sub('<[^>]+>',' ',p)).strip()for p in re.findall('<td[^>]*>(.*?)</td>',row,re.S)]
        ref=fields[0]
        if len(fields)==3:
            label=fields[1]
            string=''.join(c for c in fields[2] if 0x17000<=ord(c)<=0x187ff or 0x18d00<=ord(c)<=0x18dff)
        else:assert len(fields)==1
        first=west.find(string)
        place=str(first+1)+'–'+str(first+len(string))if first>=0 and west.count(string)==1 else ''
        segments.append((ref,label,string,place,'合行'if len(fields)==1 else ''))
    assert len(segments)==20
    # Two sides of the same fragment are distinct lines, not distinct copies.
    assert next(p for ref,l,t,p,_ in segments if '3668' in ref and 'verso' in ref)=='486–493'
    targets=set(''.join(k+v for k,v in F.items())+X+Y)
    focus=targets|K.keys()|R.keys()
    check('hand15_pieces','号面 原标 共栏 字数 对齐正文 逆组及悟幸 本轮四十六 旧四十九',
          [[r,l,k,len(t),p,chars(targets&set(t)),chars(K.keys()&set(t)),chars(R.keys()&set(t))]for r,l,t,p,k in segments],save)
    at=[]
    totals=[]
    def record(ref,t,inbody):
        entries=[(i,x)for i,x in enumerate(t,1)if x in U]
        totals.append([ref,len(t),len(entries),len({x for i,x in entries}),chars(targets&set(t)),chars(K.keys()&set(t)),chars(R.keys()&set(t))])
        for i,x in entries:
            if x in focus:at.append([ref,i,x,(i-1)//10+1 if inbody else '',(i-1)%10+1 if inbody else '',G[x]['见组']])
    record('碎金魏录正文',west,True)
    record('碎金另录正文',other,True)
    record('碎金另录序',''.join(x for x in tin.splitlines()[1]if x in U),False)
    record('海龙王经含首尾题',''.join(x for x in dragon if x in U),False)
    for ref,_,t,_,_ in segments:record(ref,t,False)
    check('hand15','录本或号面 计位 纳入字次 字种 逆组及悟幸 本轮四十六 旧四十九',totals,save)
    check('hand15_at','录本或号面 字序 字 正文行 行内 四组',at,save)
    print('diff',len(diff),diff[:7],'hits',totals[:4])
    print('practice',[v for v in totals[4:] if v[4]or v[5]])
    assert 'They both look very fake' in seals and '𗣼𗪘𗍫𗤒' in seals
    assert '𘀗𘑨𗤁𗤒' in seals and '𗚷𗸰・[𘕤𘙲𘀄?]'in seals
    rows=[]
    for ref,what,t,note in [
      ('1172977160673538054','元德二年','𗣼𗪘𗍫𗤒','原释者疑伪，剔除'),
      ('1173234756781318144','乾祐六年','𘀗𘑨𗤁𗤒','据印背录文试入1175年'),
      ('1173234756781318144','印主姓','𗚷𗸰','另列，不并入纪年'),
      ('1173234756781318144','印主名','𘕤𘙲𘀄','原释带疑问，不以福庆义定幸字')]:
        for i,x in enumerate(t,1):rows.append([ref,what,i,x,G[x]['见组'],note])
    check('hand15_seal','出处号 项 次 字 原组 处理',rows,save)
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--inputs',type=Path,required=True)
    p.add_argument('--write',action='store_true')
    if not __debug__:p.error('Assertions required')
    args=p.parse_args()
    study(args.inputs,args.write)
