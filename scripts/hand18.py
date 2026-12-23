"""Audit the sample graphs of the block-printed Tangut Homonyms against v1.17.

The date belongs to the annotation on the last leaf of Tang.22/1.
Neither the whole rhyme book nor the Homonyms is assigned to 1173.
Files and public URLs are listed in data/hand18_sources.tsv. The two PDFs
are different presentations of the same book, not independent witnesses.
Use pypdf (tested with 6.21.4) for both PDFs. If unavailable, supply the
unchanged PDFs plus UTF-8 pypdf text caches of p. 5 (hand18tab.txt) and
pp. 3–17 (hand18n.txt), in page order separated by newlines.

The position test was designed after inspecting the examples for U+17026.
It measures uniqueness within the chosen classes, not historical likelihood.
"""
import argparse
import html
import logging
import re
from pathlib import Path
from hashlib import sha256
from collections import Counter
from frames17 import source
from nucleus15 import U, read, check, chars, strings

DATE='𘀗𘑨𘃠𗀋𗤒'
W='https://www.babelstone.co.uk/Publications/JCWS_2018_3.pdf'
N='https://www.unicode.org/wg2/docs/n4957-TangutComponents.pdf'
FLUTE='https://www.babelstone.co.uk/Blog/2012/12/one-to-ten-in-tangut-and-flute.html'
DOCS=[('hand18west.pdf','hand18tab.txt',W,'f52e715aeb6f8dc57f15793e9b372491f43a2d2e07aa192a98c62a327f0d2245',4,5),
      ('hand18n.pdf','hand18n.txt',N,'1e481d10b5f5d49e2e13d24b86eb554bdb82628a90c5d33d2aeae0948129d2ea',2,17)]
# N4957 Table 1, additional component numbers on p.19.
# The JCWS fonts use PUA forms for these and for ideograph 194.
RESTORE={1:'𘫳',71:'𘫴',105:'𘫵',112:'𘫶',140:'𘫷',194:'𘝨'}


def extract(base,spec):
    name,cache,url,digest,start,end=spec
    pdf=base/name
    assert sha256(pdf.read_bytes()).hexdigest()==digest
    try:
        from pypdf import PdfReader
    except ImportError:
        return (base/cache).read_text('utf-8-sig')
    # pypdf reports thousands of duplicate image dictionary entries in
    # N4957. Only the text layer is used, with a separate normalized check.
    logging.getLogger('pypdf').setLevel(logging.ERROR)
    return '\n'.join(p.extract_text() for p in PdfReader(pdf).pages[start:end])



def cov(s):
    a=' '.join(s.split('Position Components (sample characters)')[1].split('Table 3')[0].split())
    fields=re.split(r'Top |Left and under |Left |Middle |Right |Whole ',a)[1:]
    tabs=[t.strip().split(', ') for t in fields]
    assert [len(t)for t in tabs]==[31,127,11,19,38,4]
    pairs={}
    for i,tab in zip('头左中右整包',tabs):
        for n,t in enumerate(tab,1):
            k,_,r=t.partition(' (')
            x=r.rstrip(')')
            pairs[i+str(n)]=k,x
    return pairs

def coord(s):
    compact=' '.join(s.replace(chr(0),' ').split()).split('#205')[0]
    marks=list(re.finditer(r'\b(\d+) +(0[45][AB]\d{3})\b',compact))
    return {int(t[1]):(t[2],tuple(chr(int(x,16))for x in re.findall(r'U\+\s*([0-9A-F]{5})',compact[t.end():marks[i+1].start() if i+1<len(marks) else None])))for i,t in enumerate(marks)}


def concord(base):
    table=cov(extract(base,DOCS[0]))
    numbering=coord(extract(base,DOCS[1]))
    assert list(numbering)==list(range(1,231)) and len(table)==230
    result={}
    for i,(label,(c,y))in enumerate(table.items(),1):
        pos,ucs=numbering[i]
        if i in RESTORE:
            assert '\ue000'<=c<='\uf8ff'
            c=RESTORE[i]
        if ucs:assert ''.join(ucs).startswith(c)
        else:assert i in RESTORE
        result[i]=(label,pos,c,y)
    return result


def plain(s):
    return ' '.join(html.unescape(re.sub(r'<[^>]*>',' ',s)).split())


def flute(base):
    raw=(base/'hand18flute.html').read_text('utf-8-sig')
    table=re.findall(r'<table.*?>(.*?)</table>',raw,re.S)[1]
    data=[plain(r)for r in re.findall(r'<tr.*?>(.*?)</tr>',table,re.S)][2:]
    assert len(data)==10 and 'Tang. 22/1' in plain(raw)
    assert ' '.join(DATE) in plain(raw) and '1173' in plain(raw)
    assert 'page 39a' in plain(raw)
    return [(s.split()[0],next(x for x in s if x in U),re.search(r'L\d{4}',s)[0])for s in data]


def digest(rows):
    return sha256('\n'.join('\t'.join(map(str,r))for r in rows).encode('utf8')).hexdigest()


def run(base,save):
    z=strings(base)
    ids=source(base,z)
    rows=concord(base)
    tone=flute(base)
    norm=digest([[i,*row]for i,row in rows.items()])
    note=digest([['年款',DATE],*tone])
    assert norm=='12827ebc6ac4aee2695c7826818ef1ac86bcda22f0f71ec78a4f4edd1c9a51ee'
    assert note=='6e6c3f80ebd92939dc6caa8c4fd099e9b2aaf1d0198739bccb092c2c646de41e'
    refs=[[file,url,'原件与合表',sha,norm,'西夏《同名杂字》第四、五叶，魏安 2018 表二，第199页' if n==0 else '同一版书，N4957 表一第3至17页，五件补码参第19页'] for n,(file,_,url,sha,*_)in enumerate(DOCS)]
    refs.append(['hand18flute.html',FLUTE,'取段','',note,'俄藏唐22/1，39a，乾祐癸巳年（1173）题记前五格，另计第二表所拟十音旁注'])
    check('hand18_sources','文件 来源 校验 原件散列 选段散列 位置',refs,save)
    g={r['字']:r for r in read('gate17')}
    A={t['字']for t in read('seventeenth')if t['级别']=='待证'}
    B=set('𘓧𘓦')
    C={r['字']for r in read('family17_heads')}
    D={x for x in U if len(z[x])==1}
    E=set(read('swap17')[2]['换字'])
    F={r['字']for r in read('solo17')if r['原85']=='1'}
    assert list(map(len,[A,C,D,E]))==[8,14,28,20]
    categories=[('待证',A),('幸悟',B),('共切',C),('单件',D),('异写试换',E),('独件',F)]
    def cls(x):return ' '.join(k for k,v in categories if x in v)
    scribal=[]
    for loc,x in enumerate(DATE,1):
        scribal.append(['年款',loc,'',x,'',z[x],g[x]['见组'],cls(x),'前五格，止于年'])
    for loc,(han,x,ref)in enumerate(tone,1):
        scribal.append(['谱侧',loc,han,x,ref,z[x],g[x]['见组'],cls(x),'尺工疑互倒，仍照原次'if loc in [3,4]else '魏安试读'])
    check('hand18_flute','层 次 参字 字 李号 构件序 原组 所属 读法',scribal,save)
    # Two rows encode both sides of a single graphic unit (#55, #74).
    # The test of single pieces excludes both rows instead of splitting them.
    whole={c:i for i,(_,_,c,y)in rows.items()if 189<=i<=226}
    items={c:i for i,(_,_,c,y)in rows.items()if i<=188 and len(c)==1}
    supplied={c:rows[i][-1] for c,i in items.items()if rows[i][-1] in z and c in z[rows[i][-1]]}
    assert len(supplied)==172
    focus=A|B|C|D|E
    wanted=set(''.join(z[x]for x in focus))|set('𘥌𘢡')
    parts=[]
    stats=Counter()
    for i,(label,pos,c,y)in rows.items():
        if i>188:continue
        if len(c)>1:status='并列'
        elif y=='□':status='例缺'
        elif y not in z:status='表外'
        elif c in z[y]:status='合'
        else:status='另分'
        stats[label[0],status]+=1
        if set(c)&wanted or y in focus or status!='合':
            parts.append([i,pos,c,y,z.get(y,''),' '.join(str(j)for j,u in enumerate(z.get(y,''),1)if u==c),label,status,
                          chars(x for x in focus if c in z[x])])
    check('hand18_parts','编号 格位 列件 例字 表中构形 件位 分部 比对 涉字',parts,save)
    assert sum(stats.values())==188
    sums=[]
    for b in '头左中右':
        totals=[stats[b,t]for t in ['合','例缺','表外','并列','另分']]
        sums.append([b,sum(totals),*totals])
    check('hand18_count','部 列数 合于现形 例缺 表外 并列 另分',sums,save)
    both=[]
    for x in sorted(D|whole.keys()):
        n=whole.get(x)
        both.append([x,z.get(x,''),n or '',rows[n][1] if n else '',int(x in D),int(x in whole),
                     g.get(x,{}).get('见组',''),g.get(x,{}).get('牵连数',''),'释读有疑' if n==216 else ''])
    check('hand18_whole','字 形 序 位置 仅一件 整作旁 原组 牵连数 校记',both,save)
    assert len(whole)==38 and len(D&whole.keys())==17
    extra={x for x in D-whole.keys() if z[x] in items}
    assert len(extra)==5 and sum(z[x] in supplied for x in extra)==4
    heads=[]
    for group,graphs in categories[:5]:
        for x in sorted(graphs):
            selections=[str(items[u])if u in items else '·'for u in z[x]]
            examples=''.join(supplied.get(u,'·')for u in z[x])
            heads.append([group,x,ids[x],' '.join(selections),examples,sum(u in supplied for u in z[x]),whole.get(x,''),
                          ' '.join(str(i)for i,(_,_,_,y)in rows.items()if y==x)])
    check('hand18_heads','组 字 构形 各件序 可取例字 可取数 整字为旁 例字序',heads,save)
    # Test whether the donors are simple collinear graphs of the same
    # width, with the borrowed piece in the same relative position. A graph
    # may be its own example. It cannot donate to itself.
    cohorts=[('一顶三列',r'⿱.⿲...',1,'⿲'),('三列',r'⿲...',0,'⿲'),('两列',r'⿰..',0,'⿰'),('一顶两列',r'⿱.⿰..',1,'⿰')]
    counter=[]
    controls=[]
    for tag,pattern,start,op in cohorts:
        pool={x for x in U if re.fullmatch(pattern,ids[x])}
        groups=[[],[],[],[]]
        for x in sorted(pool):
            line=z[x][start:]
            if not all(t in supplied for t in line):continue
            args=''.join(supplied[t]for t in line)
            groups[0].append(x)
            diff=x not in args and len(set(args))==len(args)
            if diff:groups[1].append(x)
            same=diff and all(re.fullmatch(op+'.'*len(line),ids[y])for y in args)
            if same:groups[2].append(x)
            pos=same and all(z[y][i]==t for i,(y,t)in enumerate(zip(args,line)))
            if pos:groups[3].append(x)
            if tag=='一顶三列' or x in A|B|C:
                controls.append([tag,x,ids[x],line,args,' '.join(ids[y]for y in args),int(diff),int(same),int(pos)])
        counter.append([tag,len(pool),*map(len,groups),chars(A&set(groups[3])),chars(C&set(groups[3]))])
    assert counter[0][1:7]==[369,14,14,1,1,'𗀦']
    check('hand18_compare','布局 总字 例齐 异源 同列数 兼同位 八字中 共切中',counter,save)
    check('hand18_trials','布局 字 构形 所查 例字 例字形 异源 同列数 兼同位',controls,save)
    print('hand18',len(rows),len(supplied),len(parts),len(heads),len(controls))

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--inputs',type=Path,required=True)
    p.add_argument('--write',action='store_true')
    if not __debug__:p.error('Assertions required')
    a=p.parse_args()
    run(a.inputs,a.write)
