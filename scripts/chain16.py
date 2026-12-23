"""A controlled substitution in the indirect chain through the grass name."""
from pieces16 import O,read,U,chars,check,index,segments,Path,argparse
from sixteenth import fresh
from three15 import ALL,TRI,chronological
from nucleus15 import phases,baseline,dating,closed_inputs
from contrary12 import sources
from revisit import inputs

def run(folder,save):
    z,r,_,w,_=inputs(folder)
    snd,_=sources(folder)
    ix=index(z)
    g={t['字']:t for t in read('gate16')}
    prev={(t['甲'],t['乙'])for t in read('gate16_pairs')if t['先见']=='逆' and t['十四订']=='0'}
    assert prev=={('𗟑',y) for y in '𗗆𗧸𘍦𘔮'}
    assert all(g[y]['近前']=='𗻠' for _,y in prev)
    def cut(x):return {v[27]+v[28] for v in r[x]if v[27]in U and v[28]in U}
    rows=[]
    for x in sorted(ix['𘢸𘢤𘢱']):
        rows.append([x,z[x],g[x]['见组'],'/'.join(snd[x]),' '.join(sorted(cut(x))),
                    int(snd[x]==snd['𗟑']),int(bool(cut(x)&cut('𗟑'))),' '.join(str(i)for i,t in enumerate(w,1)if x in t['word'])])
    assert {r[0] for r in rows if r[5] and r[6]}==set('𗟑𗫔')
    check('chain16_donors','字 形 见组 四栏 反切 同荑音 共荑切 词号',rows,save)
    now=O|fresh('全')
    assert now['𗻠']==['𗻱𗟑'] and z['𗟑']=='𘡩'+z['𗫔']
    alt=now|{'𗻠':['𗻱𗫔']}
    ten={s[0]:s[1:]for s in next(t for t in read('prior14')if t['版本']=='十三订'and t['预给']=='十段甲')['所给或类'].split()}
    m=phases()
    result=[]
    proof=[]
    for tag,loan,rule in [('仅换供者',{},''),('兼用十段',ten,''),('兼试五组',ten,ALL)]:
        tri={x:TRI[x]for x in rule}
        ops=alt|{x:[v]for x,v in tri.items()}
        ok=closed_inputs(z,ops,ix)
        init={b for b in baseline()if all(not ok(x,b) for x in b)}|{frozenset('𘓦𘓧')}
        seed,pr,_=dating(z,ops,m,base=init,loans=loan)
        assert len(seed)==len(pr)
        out,when=chronological(z,seed,loan,tri,{},rules=alt)
        by={v[0]:v for v in out}
        focus='𗻱𗫔𗻠𗗆𗧸𘍦𘔮𗟑'
        result.extend([tag,len(seed),*by[x]]for x in focus)
        print(tag,len(seed),[by[x][1:6]for x in focus],flush=True)
        proof.extend([tag,j,i,y,chars(v),chars(v&seed)] for j,(v,i,y) in enumerate(pr,1))
        if rule:check('chain16_order','字 先见 阶段 轮次 办法 出处 取段 身份',out,save)
    check('chain16','试法 最少 字 先见 阶段 轮次 办法 出处 取段 身份',result,save)
    check('chain16_proof','试法 序 阶段 指定字 成员 所取',proof,save)
if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--inputs',type=Path,required=True)
    parser.add_argument('--write',action='store_true')
    if not __debug__:parser.error('Assertions required')
    a=parser.parse_args()
    run(a.inputs,a.write)
