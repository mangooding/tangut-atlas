"""Audit nine candidate recipes and five consequences. Controls are descriptive.
The N4522 checks do not license a transfer of the depicted strokes or readings.
"""
from cycle20 import F,U,check,read,Path,argparse,defaultdict,Counter
from lex18 import load
from small18 import labels
NOTES={
'𗑦':('直','说','异写取头','𗐭 异写 F0445 前二件，接 𗣃 末三件。后者与本字另有同尾异写。','文海刻①89A11b，WHYJ 0616','说与直同有 śjw，韵异。旧谱中词句又须经直。'),
'𗔜':('快','说','异写取头','亦借 𗐭 异写起首，接 𗫧 末二件。','文海刻①51A11a','速是本条对译，另有俗义。可与直择一先试。'),
'𗁹':('迫','迫','两词取尾','气迫取气末 BE，挤压取压末 ABEAACCQ。','词 4629、317','首段短，切入构件，未获明确本音。'),
'𗙉':('噎','迫','原案','气取首件，迫取前二件。','文海刻①84A11y','释文具气迫，取形方向仍属推定。'),
'𘇏':('平定','压','移一笔','碾压、摆正各取前字，GBAA 接 DCABAABB，移第二段末 B 至段首。','律令⑪48A3、同音丁5A41 背隐','移笔未见明说。另可借设置的 𘇡 第二笔 B，免移。'),
'𘇎':('整治','压','原案','平定取左件，设置取右件。','词 15397、15401','镇压、碾压两词前字也有同件。'),
'𗼶':('脊梁','岭','同义取件','土地取左，栿梁取第三件。','文海刻③3B21a、①65B21b、①80B71b','丘脊与屋梁凭两条义项相接。'),
'𘈙':('山陵','岭','三字截笔','高、端、高各取 AA、DCAB、BAFAA。','宫廷诗甲⑲[7VB4、立②6A1a、词 12681','三处并取。两高笔码同段，构件号异。'),
'𗳲':('岭','岭','原案','脊梁与山陵各取末件。','词 11320、12681','义近可通。未见借词写定年代。'),
'𗠶':('穿刺','刺','近义换源','孔取末二件，黥取左。','文海刻①41B21a、词 8751','黥可替穿刺。解全圈时此案可省。'),
'𗳕':('歪斜','斜','异写拼笔','汉取左，测量取末七笔，合为异写 F05F7。','同音丁5B45 背隐、五音切韵 A26B.1','汉只是释语标志。回供时须换回通行形。'),
'𘔱':('歪斜','斜','原案','遮蔽、测量、斜分供 CCQ、CCCQ、GBOE。','同音丁5B45 背隐','与通行斜对调两件。不能直接取异写。'),
'𘚄':('高','高','跨句合件','耀取左，高取右。两字隔一字分属两句。','宫廷诗甲⑩9VB1','耀无同音证。全组最弱的一步。'),
'𗮋':('穿刺','高','原案','黥取左，高取左。','词 8751、文海刻①41B21a','前件义近。高供后件只有字形依据。')}
def run(folder,save):
    z,_,w,e,s,_,_,ti,W=load(folder)
    _,src=labels(folder,z)
    for x,a,key in [('𗑦','𘡊𘢤𘠁𘡑','F002D'),('𗣃','𘢌𘠁𘡑','F039A'),('𗐭','𘡊𘢤𘠡','F0445'),('𗳕','𘤧𘧳','F05F7')]:
        assert any(t[0]==key for t in src[x,a])
    for i,v in [(4629,'𗙑𗁹'),(317,'𗁹𗦛'),(15401,'𘒲𘇏'),(17231,'𘛐𘇏'),(15397,'𘒮𘇎'),(11320,'𗼶𘁱'),(12681,'𘄍𘈙𗴀𘑗'),(8751,'𗮍𗂆')]:
        assert w[i-1]['word']==v
    for loc,v in [('文海刻①89A11b','𗑦𗫂𗔜'),('同音丁5B45 背隐','𘔱𗳕𗦢𗀑𘂬𘃡𗭪𘂜'),('律令⑪48A3','𘒲𘇏'),('同音丁5A41 背隐','𘛐𘇏'),('立②6A1a','𘈙𘁙'),('宫廷诗甲⑲[7VB4','𘈙𗹭'),('文海刻①84A11y','𗙑𗁹')]:
        assert any(t['location']==loc and v in t['text']for t in e.values())
    assert z['𗑦']=='𘡊𘢤'+z['𗣃'][-3:] and z['𗔜']=='𘡊𘢤'+z['𗫧'][-2:]
    assert z['𗼶']==z['𗼻'][0]+z['𗛄'][2] and z['𗳲']==z['𗼶'][-1]+z['𘈙'][-1]
    assert W['𘈙']==W['𗹭'][-2:]+W['𘁙'][:4]+W['𗴀'][-5:]
    assert z['𗠶']==z['𗝍'][-2:]+z['𗮍'][0] and z['𘚄']==z['𘚅'][0]+z['𗴀'][-1]
    assert z['𗮋']==z['𗮍'][0]+z['𘚄'][0] and z['𗙉']==z['𗙑'][0]+z['𗁹'][:2]
    assert z['𘇎']==z['𘇏'][0]+z['𘇡'][-1]
    assert z['𘂜'][0]+z['𗳕'][-1]=='𘤧𘧳' and W['𘂜'][:5]+W['𗦢'][-7:]=='DCBOECCQCCCQ'
    assert z['𗳕'][::-1]==z['𘔱'] and W['𘔱']=='CCQ'+W['𗦢'][-4:]+W['𗳕'][:4] and 'CCQ' in W['𗀑']
    a={x for x in U-F if '𘩁' in z[x]}
    b={x for x in U-F if '𘣵' in z[x] and '高' in ti.get(x,{}).get('释义','') and x!='𗣛'}
    hits=[t for t in e.values()if a&set(t['text'])and b&set(t['text'])]
    assert len(e)==7819 and len(hits)==1 and '𘚅𗤓𗴀'in hits[0]['text'] and b==set('𗖁𗠒𗴀')
    plain=defaultdict(set);side=defaultdict(set);terms=defaultdict(list)
    for i,t in enumerate(w,1):
        q=t['word']
        if len(set(q))==len(q)==2 and set(q)<=U and all(x in W and '?'not in W[x] for x in q):
            a,b=q
            terms[q].append(i)
            plain[a].add(b)
            side[b].add(a)
    results=[];counts=Counter()
    for x in sorted(U):
        if x not in W or '?' in W[x]:continue
        v=W[x]
        counts['迫']+=int(bool(side[x]and plain[x]and len(side[x]|plain[x])>=2 and len(v)>=4))
        counts['压']+=int(len(side[x])>=2 and len(v)>=8)
        for a in sorted(side[x]):
            for j in range(2,len(v)-1):
                if W[a].endswith(v[:j]):
                    for b in sorted(plain[x]-{a}):
                        if W[b].endswith(v[j:]):results.append(['迫',x,v,a+x,x+b,j,v[:j],v[j:]])
                if j<3 or j>len(v)-5 or not W[a].startswith(v[:j]):continue
                for b in sorted(side[x]-{a}):
                    t=W[b][:len(v)-j]
                    if t!=v[j:] and t[-1:]+t[:-1]==v[j:]:results.append(['压',x,v,a+x,b+x,j,v[:j],t])
    assert any(t[1]=='𗁹'and t[3:6]==['𗙑𗁹','𗁹𗦛',2]for t in results)
    assert {t[1]for t in results if t[0]=='压' and len(t[7])>=8}=={'𘇏'}
    for t in results:t.extend(' '.join(map(str,terms[q]))for q in t[3:5])
    controls=[[k,counts[k],len({t[1]for t in results if t[0]==k}),sum(t[0]==k for t in results)]for k in '迫压']
    # A second recipe for the same head keeps the original order of all
    # retained strokes. It requires an additional donor, not another seed.
    from cycle20 import ops,trials,engine,S
    assert w[13285]['word']=='𘇡𘇏' and any(t['location']=='文海刻①5B41a'and '𘇡𘇏'in t['text'] for t in e.values())
    assert W['𘛐'][:7]+W['𘛐'][8:]==W['𘕌'] and z['𘛐'][1]==z['𘕌'][1]
    assert W['𘒲'][:4]+W['𘇡'][1]+W['𘛐'][:7]==W['𘇏']
    more=[]
    pool=0
    for x in sorted(U):
        v=W.get(x,'')
        if '?'in v or len(v)<9 or len(side[x])<3:continue
        pool+=1
        for a in sorted(side[x]):
            for j in range(3,len(v)-5):
                if not W[a].startswith(v[:j]):continue
                for c in sorted(side[x]-{a}):
                    if not W[c].startswith(v[j+1:]):continue
                    for b in sorted(side[x]-{a,c}):
                        if W[b][1:2]==v[j]:more.append([x,v,a+b+c,j,v[:j],v[j],v[j+1:],int(W[c][len(v)-j-1:len(v)-j]==v[j])])
    controls.extend([[k,pool,len({t[0]for t in more if t[-1]>=i}),sum(t[-1]>=i for t in more)]for i,k in enumerate(('三供','三供兼可移'))])
    assert any(t[2]=='𘒲𘇡𘛐'and t[0]=='𘇏'and t[-1] for t in more)
    for y in '𗑦𗔜':
        r=ops(trials()[-1])
        for x in ('𗠶',y):r[x]=r[x][:-1]
        r['𘇏']=r['𘇏'][:-1]+['𘒲𘇡𘛐']
        h=engine(z,F,overrides=r)[0](S-set('𗑦𘇏')|{'𗤲'})
        assert h.keys()==U and h['𘇏'][1]=='𘒲𘇡𘛐'
        print(y,[(x,h[x][0])for x in '𘒲𘇡𘛐𘇏𘇎'])
    check('ways20_three','字 笔码 三供 首长 初段 中笔 末段 末段下一笔同中笔',more,save)
    print(controls)
    assert F==NOTES.keys()
    rows=[]
    for t in read('route20'):
        if t['范围']=='无年代' and t['字'] in F:
            x=t['字'];gl,group,how,memo,loc,test=NOTES[x]
            rows.append([x,gl,group,t['轮次'],t['供字'],z[x],W[x],how,memo,loc,test])
    check('ways20','字 义 组 轮次 供字 形 笔码 取法 说明 出处 限度',rows,save)
    check('ways20_matches','案 字 笔码 甲词 乙词 切位 甲段 乙段原状 甲号 乙号',results,save)
    check('ways20_test','案 可试字 命中字 拼法',controls,save)
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--inputs',type=Path,required=True)
    p.add_argument('--write',action='store_true')
    if not __debug__:p.error('Assertions required')
    a=p.parse_args()
    run(a.inputs,a.write)
