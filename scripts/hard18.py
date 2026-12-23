"""Sofronov's no. 77 and the negative evidence on L1334.
Tests use source positions, not numerically identical labels in other columns.
No gloss or sound assigned from the proposed donors.
"""
from pathlib import Path
import argparse
from itertools import permutations
from collections import defaultdict
from frames17 import source
from other16 import load
from nucleus15 import read,check,chars
TARGET='𗀦'
LUCK='𘓧'
AWAKE='𘓦'
CANDIDATE='𗈋𗺣𗉝 𗎒𗄻𗉝 𗈋𗄻𗉝'
CASES=[[TARGET,'冬草分取两端与杂字三列相配',CANDIDATE,
    '甲取冬𗈋第二至五笔AABO、草名下字𗺣中件DABE、草𗉝末件CCBEA。乙取冷𗎒左、知𗄻中、草𗉝右，再覆一横。丙仍取冬草两端，中件用知。',
    '词1259冬草是能分给首尾两段的唯一二字词。别字中只有𗺣同含𘢚和𘤃，两件相邻倒置，词10950两字皆从𘤃。《杂字》列件例字冷、知、草三列位置各合。词1257冬寒与59寒冷又以寒字相接。',
    '甲丙须改横笔所盖的范围，乙须另有一横。《杂字》举例说明构件，未说此字取自三例。各案共享草字，不能据此释作冬草，也不移读。','宽取']]
NOTES=[[TARGET,'𘠀𘠱𘢚𘤃','前稿拟从《律令》同段的自己或乃取中件，距离较远。今分三案，取形均通。三案讨论的是笔形及构件出处。S1968-0077与《文海研究》、李氏字典各自的0077须分辨。']]
def publish(save):
    check('hard18_cases','字 途径 供字 取法 依据 限制 级别',CASES,save)
    check('hard18_notes','字 构件序 考按',NOTES,save)
def holdout(save):
    """Split the one seed labelled with TARGET, then admit one extra rule at a time."""
    from pieces16 import U,solve,audit
    supply=read('small18_supply')
    seed={t['出处']for t in supply if t['起始类别']=='整字'}
    tok={t['出处']:t['形']for t in supply if t['起始类别']!='整字'}
    sel={t['字']:t['所用形']for t in read('small18_order')}
    pair=tok.pop(TARGET)
    assert pair=='𘠱𘢚' and not set(pair)&tok.keys()
    tok.update({t:t for t in pair})
    inventory=[len(seed),sum(len(v)==1 for v in tok.values()),sum(len(v)==2 for v in tok.values())]
    assert inventory==[28,604,8] and TARGET not in seed|tok.keys()
    rows=[]
    for label,donors in zip('无甲乙丙',['',*CANDIDATE.split()]):
        # solve() only checks donor availability for extra rules.
        # Their stroke strings are tested separately in hard18_trial.
        ops={TARGET:[donors]}if donors else {}
        res=solve(sel,ops,seed,tok,U,False)
        if not donors:
            assert U-res.keys()=={TARGET}
            base=res
        else:
            audit(sel,res,ops,tok)
            assert res[TARGET][1:3]==('补案',donors)
            assert all(res[y]==base[y]for y in base)
        rounds=[sum(h[0]==j for h in res.values())for j in range(5)]
        assert sum(rounds)==len(res)
        rows.append([label,donors,*inventory,*rounds,len(res),chars(U-res.keys()),
                     *(res[y][0] for y in '𗈋𗺣𗉝𗎒𗄻'),res[TARGET][0]if donors else ''])
    check('hard18_hold','补案 供字 整字 单件 双件 零轮 一轮 二轮 三轮 四轮 合计 未成 𗈋 𗺣 𗉝 𗎒 𗄻 𗀦',rows,save)
def run(folder,save=False):
    z,r,w,e,snd,db,_,ti,W=load(folder)
    W.update({t['字']:t['笔画码']for t in read('strokes')if t['字']in z})
    forms=source(folder,z)
    x=TARGET
    u=LUCK
    assert forms[x]=='⿱𘠀⿲𘠱𘢚𘤃'
    assert W[x]=='AABODABECCBEA'
    assert not next(t for t in read('gate17')if t['字']==x)['牵连字']
    # WG2 N4522 pp. 53 and 612, by visually checking each source column.
    # The proposal code point on the left is not the encoded value.
    refs=[
        [53,'17026','𗀥','李2008','0088','ADCACCQAABMC'],
        [53,'17027',x,'索1968','0077',W[x]],
        [53,'17028','𗀧','史1983','0077','ACCCQDCGBEAMC'],
        [53,'1702A','𗀩','李2008','0077','ACCCQBBEAMCDMC'],
        [612,'184E7',u,'李2008','1334','AABEAAACCQOEACCQ']]
    src={(chr(int(a[0][2:],16))):a[2] for t in (folder/'unicode.txt').read_text('utf-8-sig').splitlines()
         if len(a:=t.split('\t'))==3 and a[1]=='kTGT_MergedSrc'}
    assert src[x]=='S1968-0077' and src[u]=='L2008-1334'
    for t in refs:
        y=t[2]
        assert W[y]==t[-1],(y,t[-1],W[y])
        t.extend(['U+%X'%ord(y),src.get(y,''),ti.get(y,{}).get('LFW',''),forms[y]])
    check('hard18_source','N4522页 拟位 字 所查栏 栏号 笔码 今码 Unicode来源 李号 今表形',refs,save)
    publish(save)
    words={i:t['word']for i,t in enumerate(w,1)}
    assert [words[i]for i in [1259,10950,1257,59]]==['𗈋𗉝','𗻉𗺣','𗈋𗀐','𗀐𗎒']
    a,b,c='AABO','DABE','CCBEA'
    whole={i:v for i,v in words.items()if len(v)==2}
    lex={i:v for i,v in whole.items()if all(W.get(k)for k in v)}
    log=[]
    def report(test,whole,subset):
        assert set(subset)<=set(whole)
        log.append([test,len(whole),len(subset),' '.join(map(str,sorted(subset)))])
    report('有一字或两字缺笔码的二字条',whole,whole.keys()-lex.keys())
    forward={i for i,v in lex.items()if a in W[v[0]]and c in W[v[1]]}
    reverse={i for i,v in lex.items()if a in W[v[1]]and c in W[v[0]]}
    assert forward=={1259}
    report('二字条依次供首末',lex,forward)
    report('二字条反向供首末',lex,reverse)
    pool={k for k in z if k!=x and W[k]}
    middle={k for k in pool if b in W[k]}
    report('别字有DABE',pool,middle)
    common={k for k in middle if '𘤃'in z[k]}
    both={k for k in z if k!=x and {'𘤃','𘢚'}<=set(z[k])}
    assert common==both=={'𗺣'}
    report('有DABE又从𘤃',middle,common)
    report('有DABE且含𘤃𘢚',middle,{k for k in middle if '𘤃𘢚'in z[k]})
    report('有DABE且含𘢚𘤃',middle,{k for k in middle if '𘢚𘤃'in z[k]})
    report('有DABE且含𘠱',middle,{k for k in middle if '𘠱'in z[k]})
    tri={k for k in middle if forms[k].startswith('⿲')and len(z[k])==3 and z[k][1]=='𘢚'}
    report('三列正中为𘢚',middle,tri)
    report('另与草字共两件',tri,{k for k in tri if len(set(z[k])&set(z['𗉝']))>=2})
    report('三列中件兼同草之末件',tri,{k for k in tri if z['𗉝'][-1]in z[k]})
    report('三列中件兼同冬之下左',tri,{k for k in tri if z['𗈋'][1]in z[k]})
    report('以𗺣入词',words,{i for i,v in words.items()if '𗺣' in v})
    assert snd['𗭎']==snd['𗺣']and all('𘢚𘠁'in z[k] for k in '𗭎𗺣') and '𘠁'not in z[x]
    # Control: given one top and three columns, ask how often inversion
    # is possible elsewhere before inferring a particular source.
    elsewhere=defaultdict(set)
    for y,s in z.items():
        for i in range(len(s)-1):elsewhere[s[i:i+2]].add(y)
    top={y for y in z if len(z[y])==4 and forms[y].startswith('⿱'+z[y][0]+'⿲')}
    noforward={k for k in top if not elsewhere[z[k][-2:]]-{k}}
    only={k for k in noforward if len(elsewhere[z[k][-2:][::-1]]-{k})==1}
    report('一顶三列而末对不见于他字',top,noforward)
    report('其中末对倒置在别字可见',noforward,{k for k in noforward if elsewhere[z[k][-2:][::-1]]-{k}})
    report('其中末对倒置仅见一字',noforward,only)
    assert x in only
    check('hard18_test','试法 范围 命中 字或词号',log,save)
    rows=[]
    for label,donors in zip('甲乙丙',CANDIDATE.split()):
        first,mid,end=donors
        part=W[first][1:5] if first=='𗈋' else W[first][:3]
        assert forms[mid][0]=='⿲'and z[mid][1]=='𘢚'and b in W[mid]
        assert '𘤃'==z[end][-1]and W[end].endswith(c)
        head=''if first=='𗈋'else 'A'
        assert head+part+b+c==W[x]
        assert len(set(donors))==3 and x not in donors
        rows.append([label,donors,head,part,b,c,*(forms[y]for y in donors),head+part+b+c])
    check('hard18_trial','案 供字 另加 首取 中取 末取 首字形 中字形 末字形 所得',rows,save)
    holdout(save)
    print('shape',[(r[0],r[1],r[2])for r in log],flush=True)
    # 'll' as a table label is not the same test as a transcription
    # beginning with l. Keep the tone field and the actual strings separate.
    def sound(k):
        return '/'.join(v if v and '?'not in v else '—' for v in snd[k])
    def category(k):
        def value(f):
            s=ti.get(k,{}).get(f,'') or ''
            return str(s) if s not in ('?','0')else ''
        return tuple(value(f)for f in ('Cᵢ','韵类','声调'))
    def three(k):return forms[k].startswith('⿲')and len(z[k])==3
    def good(k):return all(category(k))
    assert category(AWAKE)==('ll','64','1')
    assert not any(category(u))
    assert db[u]=={'𘧛𘢔𘫿','𘧛𘢔𘤻'}
    assert {k for k in z if '𘧛'in z[k]}=={u,AWAKE}
    rows=[]
    sample=[]
    def summarize(test,keys):
        have={k for k in keys if good(k)}
        exact={k for k in have if category(k)[0]=='ll'}
        r64={k for k in have if category(k)[1]=='64'}
        sample.append([test,len(keys),len(have),sum(category(k)[2]=='1' for k in have),sum(category(k)[2]=='2'for k in have),
                       chars(exact),chars(r64),chars(r64&exact)])
        for k in sorted(keys):
            rows.append([test,k,forms[k],*category(k),sound(k),int(good(k))])
    summarize('首字与义参',set('𘓧𘓦𘅝𗼕𗇌𘜶𗟦'))
    for end in '𘫿𘤻':
        q={k for k in z if k!=u and z[k].endswith(end)}
        summarize('凡末'+end,q)
        flatend={k for k in q if three(k)}
        summarize('三列末'+end,flatend)
        if end=='𘤻':
            assert {k for k in flatend if category(k)[1]=='64'}==set('𗩟𗿩')
            summarize('三列末𘤻除共尾𘤜𘤻',{k for k in flatend if z[k][-2]!='𘤜'})
    summarize('三列中𘢔',{k for k in z if k!=u and three(k)and z[k][1]=='𘢔'})
    ll64={k for k in z if category(k)[:2]==('ll','64')}
    summarize('同悟声母韵类',ll64)
    twins={k for k in z if k!=u and all(any(s.endswith(y)for s in db[k])for y in '𘫿𘤻')}
    summarize('异写两末均见',twins)
    check('hard18_luck','试法 字 形 Cᵢ 韵类 调 四栏 三项齐',rows,save)
    check('hard18_filter','试法 字数 三项齐 平 上 同悟母 同悟韵 兼同',sample,save)
    print('luck',[(v[0],*v[1:5],v[-1])for v in sample])
    # Reference test: for a graph with three columns, can its initial
    # be copied from a shorter two-column graph with the same left component?
    # No pair has a second shared component. No prediction for an absent field.
    test=[]
    by=defaultdict(set)
    for k in z:
        for t in z[k]:by[t].add(k)
    for t,peers in sorted(by.items()):
        short={k for k in peers if forms[k].startswith('⿰'+t)and len(z[k])==2}
        long={k for k in peers if forms[k].startswith('⿲'+t)and len(z[k])==3}
        for y in sorted(long):
            for a0 in sorted(short):
                if set(z[y][1:])&set(z[a0][1:]) or t in z[y][1:]+z[a0][1:]:continue
                iq=category(a0)
                oq=category(y)
                valid=good(a0) and good(y)
                test.append([t,len(peers),a0,y,forms[a0],forms[y],*iq,*oq,
                             *[int(i==j)if valid else '' for i,j in zip(iq,oq)],int(iq==oq) if valid else ''])
    focus=[]
    for v in test:
        if v[1]!=2:continue
        pair=v[2]+v[3]
        matches=' '.join(str(i)for i,k in words.items() if pair in k or pair[::-1] in k)
        focus.append([*v,matches])
    check('hard18_front','首件 含件数 短字 长字 短形 长形 短母 短韵 短调 长母 长韵 长调 同母 同韵 同调 三同 相邻词号',focus,save)
    counts=[]
    for two in (True,False):
        grp=[v for v in test if not two or v[1]==2]
        ok=[v for v in grp if v[-1]!='']
        counts.append(['仅共两字'if two else '全取',len(grp),len(ok),*[sum(t[i]for t in ok)for i in (-4,-3,-2,-1)]])
    six=[v for v in test if v[1]==2 and v[-1]!='']
    assert len(six)==6 and all(v[-2]for v in six)
    lhs=tuple(v[8]for v in six)
    rhs=tuple(v[11]for v in six)
    assert lhs==rhs and lhs.count('1')==2 and lhs.count('2')==4
    perm=list(permutations(rhs))
    assert len(perm)==720 and perm.count(lhs)==48
    print('pairs',counts,'same tone permutations',perm.count(lhs),len(perm))
    check('hard18_pair','条件 字对 可检 同母 同韵 同调 三同',counts,save)
    assert any(v[2:4]==[AWAKE,LUCK]for v in test)
if __name__=='__main__':
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument('--inputs',type=Path,required=True)
    a.add_argument('--write',action='store_true')
    if not __debug__:a.error('Assertions required')
    opt=a.parse_args()
    run(opt.inputs,opt.write)
