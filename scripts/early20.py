"""Dating evidence from an imperial blockprint, a seal and two manuscript records.

For re-extraction, use --inputs with pypdf and the original files.  The
published per-character index alone suffices to recover the 1149 sequence
for downstream chronological tests.  Numbers following segment identifiers
are local positions, not numbers of columns in the original leaf.
"""
import re
from hashlib import sha256
from collections import defaultdict
from nucleus15 import U, read, check, chars, argparse, Path

ROOT='https://www.orientalstudies.ru/rus/images/pdf/journals/'
PDF='early201149.pdf'
SHA='78ad136950cfc407790ccd00b41d561fb9b1344f2c47ee93c76d516713f3dae2'
TEXT='449d3b347e74f32f812256174a0e77c42e34ef2f5fb06877206b62d87faf8f0d'
RECEIPT='𘑐𘅞𗥦'
MONTH='𗤒𘕕𗼑𗍫𗰗𗥃𗾞'
OFFICE='𘝞𗃮𘃡𗇋'
LINE='𘀗𘑨𗛴□𗍫𗰗𗒹'+MONTH+OFFICE
DEED=LINE.replace('□','')
SOURCES=[
 ['后序',PDF,ROOT+'WMO_12_2_v.6_2020_04_hamanaka_sizova.pdf#page=12',
  'Saya Hamanaka、Alla A. Sizova 2020，页67–68、74–82，图版83–84。俄藏Tang.109，旧6796、6821，21R4至23L9',
  '1149','木刻本。取夏文御制后序发愿文，题名只算一次。23L7月、日之前留白，不增字。',SHA],
 ['粮契','ink12.html','https://www.babelstone.co.uk/Tangut/Huaya.html#Or_12380_2349',
  'Andrew West 所录英藏Or.12380/2349，覆押红印',
  '1168','朱印存三字，方括号内拟补不计。日期据对面预印年款和手填数字，见ink12。只系用印，不能定刻印年。',
  '4f1e4008585c84d3f80b3c24b2383fe4d0ec843a778a1c51def6a91949fd7873'],
 ['契首','early19shi.pdf','https://xbbjb.ucass.edu.cn/__local/0/95/8C/F51FE0BE342023A060035AAEF20_AFB484EE_1AC283.pdf#page=2',
  '史金波2014《黑水城出土西夏文卖人口契研究》，页122，5949-29，录文第一行至第二行前三格',
  '1184或1196','据整理者刊出字形比定，非直接释草。甲辰与二十七年相违。第四格辰的上部待核，暂缺。与early19契内七名、ink12契尾同一件。',
  '594e6bd1675fd4acca4548b062a0981230de55ad04c636b3cf9929e1d9414d30'],
 ['同式','early19shi.pdf','https://xbbjb.ucass.edu.cn/__local/0/95/8C/F51FE0BE342023A060035AAEF20_AFB484EE_1AC283.pdf#page=3',
  '同上，页123，4597，录文第一行第四格至末',
  '1199','年月日至立约者十一格与上件同式。仅校月日与职字，不给前一件补年。与ink12同一件。',
  '594e6bd1675fd4acca4548b062a0981230de55ad04c636b3cf9929e1d9414d30'],
 ['莫高','mogao13.pdf','https://www.dpm.org.cn/Uploads/File/2020/04/07/u5e8bf25fd6df0.pdf#page=10',
  '《敦煌“西夏石窟”的年代问题》2020，页13，第65窟清沙题记',
  '拟1085','据该文由甲丑校为乙丑所作的推定。此页仅有汉译，不从汉译反填西夏字，暂不入年表。',
  '41abb6e1be39ab6479f22ddb0b18f8605816b7475fb54ce2cf640a08dbe98678']
]

def post(folder=None):
    """Restore the published index and verify character order, ignoring local OS encoding."""
    seq=['']*678
    for t in read('early20_post'):
        for n in t['总位'].split():
            i=int(n)-1
            assert 0<=i<len(seq) and not seq[i]
            seq[i]=t['字']
    result=''.join(seq)
    assert sha256(result.encode()).hexdigest()==TEXT
    return result

def inputs(folder):
    import json
    block=(folder/'ink12.html').read_text('utf-8-sig').split('id="Or_12380_2349"',1)[1].split('</h3>',1)[1].split('<h3',1)[0]
    assert '1168' in block and '𘓺𘃸𗍫𗰗𗤒' in block and RECEIPT+'[𘏿]'in block
    words=json.loads((folder/'tin6.json').read_text('utf-8-sig'))['words']
    for i,q in [(12093,'𘀗𘑨'),(4881,'𗛴𗵃'),(2542,'𗍫𗰗'),(3524,'𗒹𗤒'),(16280,'𘕕𗼑'),(17703,'𘝞𗃮')]:
        assert words[i-1]['word']==q
    where={t['字']:t['位置']for t in read('ink12')}
    for i,x in enumerate(OFFICE,1):
        assert all(f'IOM_{p}·1职{i}' in where[x]for p in ['5949_29','4597'])

def rows_from_index(folder):
    s=post(folder)
    return [(int(t['论文页']),t['录文段号'],s[int(t['总起'])-1:int(t['总止'])])
            for t in read('early20_ranges')]

def extract(folder,save=False):
    inputs(folder)
    for _,name,*_,sig in SOURCES:
        assert sha256((folder/name).read_bytes()).hexdigest()==sig,name
    try:
        from pypdf import PdfReader
    except ModuleNotFoundError:
        if save:raise SystemExit('Generating tables requires pypdf.')
        # Recheck both the exact original PDF digest and its published
        # index on systems without a PDF parser. Do not claim re-extraction.
        print('pypdf not installed. Checking the frozen PDF and the published index only.')
        return rows_from_index(folder)
    book=PdfReader(folder/PDF)
    assert len(book.pages)==30
    assert '1149' in book.pages[5].extract_text()
    records=[]
    for page in range(74,83):
        text=book.pages[page-63].extract_text()
        assert text.strip().startswith(str(page))
        for line in text.splitlines():
            t=''.join(re.findall('[𗀀-𘟿]',line))
            if not t:continue
            m=re.match(r'^(2[123][RL][1-9](?:–(?:2[123])?[RL]?[1-9])?)\s',line)
            if m:records.append([page,m[1],t])
            else:
                assert page in (77,78,79) and line.startswith(t)
                records[-1][2]+=t
    assert len(records)==45 and records[0][1]=='21R4–6' and records[-1][1]=='23L8–9'
    assert records[-2][2]=='𘓺𘃸𗽬𗀋𗪟𗤒𗼑𗾞'
    whole=''.join(t[2]for t in records)
    assert sha256(whole.encode()).hexdigest()==TEXT and set(whole)-U=={'𗼖'}
    return records

def run(folder,save):
    records=extract(folder,save)
    check('early20_sources','类 文件 来源 定位 年代 取舍 底本SHA256',SOURCES,save)
    g={r['字']:r for r in read('gate18')}
    rev=[(r['甲'],r['乙'])for r in read('reverse19')if r['甲']!='𘝵']
    loop={r['字'] for r in read('ring19_heads')}-set('𗄡𗱓')
    assert len(rev)==28 and len(loop)==14
    marks=set('𗡼𗎊𘔺𘘡')
    roles={t['字']:t['兼共切']for t in read('role19')}
    def ann(x):
        return [g.get(x,{}).get('见组',''),int(x in loop),chars(b for a,b in rev if x==a),
                chars(a for a,b in rev if b==x),int(x in marks),roles.get(x,''),
                chars(u for u,w in roles.items()if x in w)]
    index=defaultdict(list)
    start=0;loc=[]
    for page,seq,graphs in records:
        loc.append([page,seq,start+1,start+len(graphs),len(graphs),len(set(graphs)),sha256(graphs.encode()).hexdigest()])
        for i,x in enumerate(graphs,1):index[x].append((start+i,page,seq,i))
        start+=len(graphs)
    assert start==678 and len(index)==329
    check('early20_ranges','论文页 录文段号 总起 总止 字次 字种 段SHA256',loc,save)
    details=[]
    for x,positions in sorted(index.items()):
        details.append([x,'U+%X'%ord(x),int(x in U),len(positions),' '.join(str(v[0]) for v in positions),
                        ' '.join(f'{p}·{q}·{i}' for _,p,q,i in positions),*ann(x)])
    head='原见组 在互待组 为逆甲时乙 为逆乙时甲 合禁四字 共切长字 共切短字'
    check('early20_post','字 码位 在表 次数 总位 论文页及段号及段内位 '+head,details,save)
    printed=post(folder)
    # Verified visually in the facsimiles on pp. 83–84. The Tangut and
    # Chinese versions are parallel phrases, not letter-for-letter glosses.
    samples=[]
    for n,x,plate,line,pos,ref,note in [
        (29,'𘉡',83,'21R7',6,'18R4','威灵句。与21L4首字对读，均为短形右加。'),
        (36,'𗃡',83,'21R7',13,'18R4','后接一字方换行。旧珠组甲，仍晚于碑中乙。'),
        (94,'𘉡',83,'21L4',1,'18R7–8','救世句。位于图版左半第4行首。'),
        (503,'𗡼',84,'23R5',8,'20R4–5','后紧接𘈷𘈷𘃾𘃾。原来较早的碑例不变。'),
        (662,'𗪛',84,'23L8',8,'21R4–5','帝号。旧珠组甲，仍晚于碑中乙。')]:
        assert printed[n-1]==x
        _,p,q,i=next(a for a in index[x]if a[0]==n)
        samples.append([x,n,p,q,i,plate,line,pos,ref,note])
    assert printed[503:507]=='𘈷𘈷𘃾𘃾'
    check('early20_plate','字 总位 录文页 录文段号 段内位 图版页 夏文列 列内位 汉文参照 校记',samples,save)
    rows=[]
    for name,run in [('粮契',RECEIPT+'[𘏿]'),('契首',LINE),('同式',MONTH+OFFICE)]:
        for i,x in enumerate(run.replace('[','').replace(']',''),1):
            note='实见'
            if name=='粮契' and x=='𘏿':note='拟补不计'
            if x=='□':note='辰待校不计'
            place=('红印'+str(i) if name=='粮契'else
                   '一行'+str(i+3) if name=='同式' else
                   '一行'+str(i) if i<=15 else '二行'+str(i-15))
            rows.append([name,place,i,x,note,*(ann(x)if note=='实见' else ['']*7)])
    check('early20_paper','类 位置 顺位 字 取舍 '+head,rows,save)
    result=[]
    for name,t in [('后序',printed),('粮契',RECEIPT),('契首',DEED),('同式',MONTH+OFFICE)]:
        w=set(t)&U
        result.append([name,len(t),len(w),chars(set(t)-U),*[chars(x for x in w if g[x]['见组']==h)for h in '瓜碑牌珠'],
                       chars(x for x in w if not g[x]['见组']),chars(w&loop),chars(w&set(''.join(a+b for a,b in rev))),chars(w&marks)])
        print(name,len(t),len(w),[len(k) for k in result[-1][4:9]],*result[-1][9:])
    check('early20','类 取字次 表内种 表外 瓜 碑 牌 珠 旧未见 十四字 逆序端 合禁四字',result,save)

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--inputs',type=Path,required=True)
    p.add_argument('--write',action='store_true')
    if not __debug__:p.error('Assertions required')
    args=p.parse_args()
    run(args.inputs,args.write)
