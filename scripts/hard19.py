"""Compare L1334 under old and new glyph segmentation, and test U+17026
on the other top-plus-three-column heads. Only previously used inputs.
The tests are post hoc controls. A mechanical onset/rime splice is never
imported into an empty pronunciation field.
"""
import argparse
from collections import Counter,defaultdict
from pathlib import Path
import re
from itertools import permutations
from bridges import partition
from frames17 import source
from nucleus15 import chars,read,check
from other16 import load
from solo17 import strokes,stroke_map

def run(d,save):
    z,r,w,e,snd,db,_,ti,W=load(d)
    W.update({t['字']:t['笔画码'] for t in read('strokes') if t['字']in z})
    U=set(z)
    forms=source(d,z)
    u,x='𘓧𗀦'
    def sound(k):
        return len(snd[k])==4 and all(s and '?' not in s for s in snd[k])
    def gloss(k):return ti.get(k,{}).get('释义')or ''
    def tone(k):
        v=ti.get(k,{}).get('声调')
        return v if v in ('1','2') else ''
    def li(k):return snd[k][0] if '?'not in snd[k][0]else ''
    def length(s):return sum(map(strokes,s))
    def splice(a,b):
        pieces=[]
        for i,col in enumerate((0,1,3,4)):
            left=partition(snd[a][i],col)[0]
            right=partition(snd[b][i],col)[1]
            pieces.append(left+right if left and right else '')
        return pieces
    def compare(v,q,ok):
        return [int(a==b)if a and ok else '' for a,b in zip(v,snd[q])]

    # N5134 p.22, 18AFF row. Checked against all 133 listed code points.
    # Use additions and removals relative to the project's IDS sequence.
    flag={k for k in U if '𘫿'in z[k]}
    n5134=(flag-{'𘗴'})|set('𗈬𘅉𘅛𘅵𘄶𘅱')
    assert len(n5134)==133 and len(n5134&U)==129 and u in n5134
    assert W[u]=='AABEAAACCQOEACCQ' and W['𘓦']=='AABEAAACCCQ'
    assert db[u]=={'𘧛𘢔𘫿','𘧛𘢔𘤻'}
    vocab=stroke_map({k:z[k]for k in U-{u}},W)
    assert all(set(vocab[k])=={v}for k,v in zip('𘧛𘢔𘤻',('AABEAAA','CCQO','EACCQ')))
    detail=[]
    for k in sorted(flag|n5134):
        ids=z.get(k,'')
        alt=ids.replace('𘫿','𘤻')
        other=k in U and '𘫿'in ids and alt in db[k]
        ok=k in n5134 and other and bool(W[k]) and length(alt)==len(W[k])
        sections=[]
        if ok:
            for j,t in enumerate(alt):
                seq=W[k][length(alt[:j]):length(alt[:j+1])]
                if ids[j]=='𘫿':assert seq=='EACCQ'
                sections.append(seq)
        detail.append([k,int(k in n5134),int(k in flag),ids,length(ids)if ids else '',alt if other else '',
                       W.get(k,''),len(W.get(k,''))or '',int(ok),' '.join(sections),ids.count('𘫿')if ok else '',
                       tone(k),li(k)if k in U else ''])
    controls=[a for a in detail if a[0]!=u and a[8]]
    assert len(controls)==114 and sum(t[10]for t in controls)==118
    check('hard19_ends','字 N5134所列 今从768 今序 今笔数 换316另序 旧笔码 旧笔数 所列且可切 分段 旧件处数 调 李栏',detail,save)

    # Separate stroke comparison, independent of whether the first component
    # was assigned a distinct Unicode number. Keep all competing pairs.
    by=defaultdict(set)
    for k in U:
        if len(W[k]) in (11,16):by[W[k][:9]].add(k)
    pairs=[]
    for p,keys in sorted(by.items()):
        for a,b in permutations(sorted(keys),2):
            if len(W[a])!=11 or len(W[b])!=16 or W[a][9]==W[b][9]:continue
            same=int(tone(a)==tone(b))if tone(a)and tone(b)else ''
            eq=int(snd[a]==snd[b])if sound(a)and sound(b)else ''
            pairs.append([a,b,p,W[a][9:],W[b][9:],z[a],z[b],li(a),li(b),tone(a),tone(b),same,eq])
    assert len(pairs)==48 and Counter(v[-2]for v in pairs)=={1:24,0:20,'':4}
    assert [t[:2]for t in pairs if t[1]==u]==[['𘓦',u]]
    print('pairs',len(pairs),Counter(v[-2]for v in pairs),Counter(v[-1]for v in pairs))
    check('hard19_first','短字 长字 同九笔 余二笔 余七笔 短形 长形 短李 长李 短调 长调 同调 四音同',pairs,save)

    # Single appearances and nested textual excerpts. Positions are
    # one-based within a supplied segment, not line numbers on the leaf.
    segs=[]
    for q in sorted(e.values(),key=lambda t:(t['location'],t['id'])):
        text=q['text']
        if '𗈋𗉝'in text or q['location']in ('论语⑥4A7','论语⑥4B2','论语⑥4B4'):
            segs.append([q['location'],q['id'],len(text),text.index('𗈋𗉝')+1 if '𗈋𗉝'in text else '',
                         text[:10],text.count(x),text.count(u),
                         ' '.join(sorted(t['location']for t in e.values()if len(t['text'])>len(text)and t['text'].startswith(text)))])
    assert not any(x in t['text']or u in t['text'] for t in e.values())
    assert len(segs)==6 and any(t[0]=='律令⑮29B1'and t[-1]=='律令⑮29B3'for t in segs)
    check('hard19_lines','原索引 段号 格数 冬草起格 前十格 𗀦频 𘓧频 全段为所列段前缀',segs,save)

    # Require a coherent component alignment in the target only. The
    # donor search itself, like the earlier winter-grass search, is
    # over every contiguous stroke span, even across a component boundary.
    roll=sorted(k for k in U if re.fullmatch('⿱.⿲...',forms[k]))
    have=[k for k in roll if length(z[k])==len(W[k])]
    lex={i:t['word']for i,t in enumerate(w,1)if len(t['word'])==2 and all(W.get(k)for k in t['word'])}
    assert (len(roll),len(have),len(lex))==(369,312,16048)
    tested=[]
    hits=[]
    for q in have:
        left=W[q][:length(z[q][:2])]
        end=W[q][-strokes(z[q][-1]):]
        pairs=[(i,a,b) for i,(a,b) in lex.items()if len({a,b,q})==3 and left in W[a]and end in W[b]]
        tested.append([q,forms[q],W[q],left,end,len(pairs),' '.join(str(i)for i,a,b in pairs)])
        for i,a,b in pairs:
            ok=all(sound(k)for k in (a,b,q))
            direct=splice(a,b)
            reverse=splice(b,a)
            eq=compare(direct,q,ok)
            rev=compare(reverse,q,ok)
            hits.append([q,i,a+b,len(pairs),len(left),len(end),int(ok),li(q),direct[0],reverse[0],
                         eq[0],rev[0],int(all(eq)) if '' not in eq else '',int(all(rev)) if '' not in rev else ''])
    check('hard19_trials','字 形 笔码 顶左段 右段 候选数 词号',tested,save)
    one=[t for t in hits if t[3]==1]
    assert len(one)==36 and [v[1]for v in one if v[0]==x]==[1259]
    assert not any(li(k)in ('tsjị2','śur1')for k in U)
    assert next(v[8:10]for v in one if v[0]==x)==['tsjị2','śur1']
    small=[t for t in one if t[4]>=4 and t[5]>=5]
    summary=[]
    for label,group in [('全取',hits),('仅一条',one),('仅一条且首四末五以上',small)]:
        row=[label,len({t[0]for t in group}),len(group),sum(t[6]for t in group)]
        for i in range(10,14):
            use=[t[i]for t in group if t[i]!='']
            row.extend([len(use),sum(use)])
        summary.append(row)
    assert summary[1][4:]==[28,0,28,0,22,0,22,0]
    print('words',summary)
    check('hard19_cut','范围 字数 字词对 四栏俱备 李顺可比 李顺合 李倒可比 李倒合 四顺可比 四顺合 四倒可比 四倒合',summary,save)
    rows=[t for t in hits if t[3]==1 or 1 in t[10:]]
    check('hard19_one','字 词号 二字词 候选数 首笔数 末笔数 三字四栏俱备 本字李 李顺拼 李倒拼 李顺合 李倒合 四顺合 四倒合',rows,save)

if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--inputs',type=Path,required=True)
    ap.add_argument('--write',action='store_true')
    if not __debug__:ap.error('Assertions required')
    opt=ap.parse_args()
    run(opt.inputs,opt.write)
