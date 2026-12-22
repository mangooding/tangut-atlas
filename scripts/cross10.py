"""Tenth pass: one lexical source, one unique donor in the same unified rhyme."""
import argparse
from seventh import check
from pathlib import Path
from collections import defaultdict,Counter
from revisit import inputs,STOP2
from extend import read

def audit(base,save):
    Z,R,L,words,E=inputs(base)
    U=set(Z)
    F={t['字']for t in read('ninth_gaps')}
    C={t['字']:t['原对'] for t in read('control')}
    tone={x:{(t[22],t[23])for t in R[x] if t[22].isdigit() and t[23] in ('1','2')}for x in U}
    syll={x:next(iter(t))for x,t in tone.items() if len(t)==1}
    src=defaultdict(set)
    for x,z in Z.items():
     for j in range(len(z)):
        for k in range(j+1,len(z)+1):src[z[j:k]].add(x)
    terms=defaultdict(lambda:defaultdict(list))
    for i,a in enumerate(words,1):
     w=a['word']
     if len(w)==2 and set(w)<=U and w[0]!=w[1]:
        for x,y in (w,w[::-1]):terms[x][y].append('词'+str(i))
    for t in E.values():
     w=t['text']
     if '文海' in t['work'] and len(w)>2 and w[0] in U and w[1]=='𗫂':
        for y in sorted((set(w[2:])&U)-set(STOP2)-{w[0]}):terms[w[0]][y].append(t['location'])
    def pairs(x,mirror=False):
     if x not in syll:return
     z=Z[x];a=syll[x]
     for j in range(1,len(z)):
        a1,a2=src[z[:j]]-{x},src[z[j:]]-{x}
        if mirror:a1,a2=a2,a1
        q=a1 & terms[x].keys()
        if not q:continue
        t={v for v in a2 if v in syll and syll[v][0]==a[0]}
        for v in sorted(t):
            for u in sorted(q-{v}):
                yield (x,v+u if mirror else u+v,j,u,v,a[0],a[1],syll[v][1],len(a1),len(a2),len(t),' '.join(sorted(terms[x][u])))

    rows,summary = [],[]
    for mirror in [False,True]:
        for label,group in [('待考',F),('原对',set(C)),('其余',U-F-set(C))]:
            matched = [t for x in sorted(group)for t in pairs(x,mirror)]
            unique = [t for t in matched if t[10]==1 and
                      all(Z[t[0]] not in Z[y] for y in t[1])]
            side = '反' if mirror else '正'
            if label!='其余':
                for t in matched:
                    x,uv = t[:2]
                    rows.append((label,side,*t,int(t in unique),C.get(x,'')))
            for method,ls in [('同韵',matched),('独供且无整形',unique)]:
                for cond in ['同调','异调','全']:
                    pick = [t for t in ls if cond=='全' or (t[6]==t[7])==(cond=='同调')]
                    summary.append((label,side,method,cond,len(group),len(group & syll.keys()),
                        len({t[0]for t in pick}),len(pick),len({t[0]for t in pick if C.get(t[0])==t[1]})))
    main = [(t[2],t[3]) for t in rows if t[0]=='待考' and t[1]=='正' and t[-2]]
    assert set(main)=={('𗃽','𗃫𗂯'),('𗽝','𗉔𘝸'),('𗽝','𗼻𘝸'),('𘇾','𘁤𗻲')}
    assert R['𗸘'][0][3]=='U+17E20' and R['𗸠'][0][27:29]==['𘕯','𗽝']
    assert R['𗽝'][0][27:29]==['𗾂','𗸘']
    assert [j for j,t in enumerate(words,1) if len(t['word'])==2 and
            t['word'][1]=='𗉔' and '𘤆' in Z.get(t['word'][0],'')]==[401,11528]
    assert any('𗃫𗫂' in t['text'] and '𗃽' in t['text'] and '54A31a' in t['location'] for t in E.values())
    cases=[
        ('𗃽','同词共首兼同韵','𗃫𗂯','𗃫取首二件𘠈𘤩，𗂯取首二件𘠁𘨃。',
         '词683穷困。刻①54A31a又以本字释𗃫。能供后段的十三字，按本表唯一综合韵、调取舍，独𗂯同第85韵。李栏war1、gar2。',
         '睡眠与穷困义远。二字调异，后字也非本字切下。未见以此为常例。','宽取'),
        ('𗽝','地名与同韵末件','𗼻𘝸','𗼻取首件𘤆，𘝸取末件𘩩。',
         '《文海》①26A42b释地名，用𗼻。后段可取𗿃、𘛕、𘝸，仅末字同综合第18韵。瓜州见词11528、律令⑩27B9、34B3及瓜州案司名，州亦有𘤆。',
         '𗉔也可供前段。第18韵有平上之别，李栏kiwa1与khia2不同。明切𗾂𗸘不能直接合形。早期司名只能断其已用。','宽取')]
    for x,_,uv,*_ in cases:
        assert (x,uv) in main
    check('cross10_paths','组 次序 字 供字 切位 词释字 韵字 综合韵 本调 供调 可供词释段 可供韵段 同韵数 位置 独供无整形 原对',rows,save)
    check('cross10_control','组 次序 取法 调类 组数 可比 有合字 切位对数 含原对字',summary,save)
    check('cross10_cases','字 途径 供字 取法 依据 限制 级别',cases,save)
    print(len(rows),len(summary),main)
    print([r for r in summary if r[0]=='原对' and r[2]!='同韵'])


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--inputs',type=Path,required=True)
    p.add_argument('--write',action='store_true')
    if not __debug__:
        p.error('Assertions must be enabled')
    args=p.parse_args()
    audit(args.inputs,args.write)
