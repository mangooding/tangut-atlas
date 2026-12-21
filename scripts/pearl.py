"""Build a private synoptic edition. Source images and benchmark data are NOT bundled."""
import argparse
import csv
import json
import base64
from pathlib import Path
from hashlib import sha256
from collections import defaultdict

ROOT = Path(__file__).resolve().parents[1]
NAME = '番汉合时掌中珠校录'
FIELDS = 'hwgs'
LABEL = '右注 夏词 汉译 左注'.split()


def read(name):
    with (ROOT/'data'/(name+'.tsv')).open(encoding='utf-8-sig') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def load(folder, name, n):
    path = folder/(name+'.parquet')
    if path.exists():
        import duckdb
        records = duckdb.connect().execute(
            'SELECT id,page,folio,role,text FROM read_parquet(?) ORDER BY id', [str(path)]).fetchall()
    else:
        records = json.loads((folder/(name+'.json')).read_text('utf8'))
    assert len(records) == n, name
    return records


def collate(folder):
    g = load(folder, 'luo_glossary', 2898) + load(folder, 'luo_preface', 16)
    w = load(folder, 'zzz_wb', 4053)
    t = load(folder, 'zzz_typeset', 1085)
    by = {k[-10:]:v for k,_,_,_,v in g}
    by.update({'r'+k[-9:]:v for k,_,_,_,v in w})
    assert len(by)==6967
    def expand(q):
        if not q.startswith('@'):
            return q
        vals = []
        for v in q.split('/'):
            k, *pos = v[1:].split(':')
            vals.append(by[k][slice(*map(int,pos))] if pos else by[k])
        return '／'.join(vals)

    edits = {r['图栏格']:r for r in read('palm_edits')}
    links = defaultdict(list)
    result = []
    for r in read('palm_plates'):
        serial, page, box, loc, to, note = r.values()
        links[to].append(serial)
        result.append([serial,int(page),box,'正误' if serial.startswith('正') else '补遗','','',loc,'','','',note,to,'',''])
    for r in read('palm_ends'):
        k,box,kind,main,desc = r.values()
        result.append([k,int(k.split('.')[0]),box,kind,'','',main,'','','',desc,'','',''])
    catalog = []
    for r in read('palm_map'):
        k = r['图栏格']
        n,c,i = map(int,k.split('.'))
        old = [expand(r[x]) for x in LABEL]
        vals = dict(zip(FIELDS,old))
        note, flags = r['前校记'], list(r['旧标'])
        if k in edits:
            e = edits.pop(k)
            note = e['校记']
            if e['栏']!='-':
                for col,value in zip(e['栏'], e['新读'].split(),strict=True):
                    vals[col] = value
                    flags[FIELDS.index(col)]='订'
        witnesses = []
        for ref in r['参校号'].split():
            at, ids = ref.split(':')
            witnesses.append(at+'　'+' · '.join(by.get(z,'—') for z in ids.split(',')))
        kind = ('夏序' if vals['w'] else '汉序') if not i else ('轮图' if k=='30.4.1' else '正文')
        result.append([k,n,r['框'],kind,*vals.values(),''.join(flags),r['栏号'],note,
                       ' '.join(links[k]),' ｜ '.join(witnesses),
                       ' · '.join(v or '—' for v in old) if list(vals.values())!=old else ''])
        catalog.append([k,n,kind,''.join(flags),len(witnesses),len(links[k]),int(old!=list(vals.values())),
                        *(len(vals[x]) for x in FIELDS)])
    assert not edits and len(catalog)==844 and len(result)==934
    assert {r[1] for r in result} == set(range(1,47))
    assert all(s[11] in {r[0] for r in result} for s in result[:81] if s[11])
    result.sort(key=lambda r:r[1])
    roles = dict(han_phonetic='h',tangut_word='w',han_word='g',tangut_phonetic='s')
    wb = []
    for key,page,leaf,role,value in w:
        head = role=='heading'
        x = ('w' if any(0x17000<=ord(u)<0x18800 or 0x18d00<=ord(u)<0x18d30 for u in value) else 'g') if head else roles[role]
        if not wb or page!=lastpage or FIELDS.index(x)<=FIELDS.index(last) or head!=washead:
            wb.append([f'{page}.{leaf}.{int(key[-3:])}',0,'','俄影','','','','','','','','','',''])
        wb[-1][4+FIELDS.index(x)] = value
        wb[-1][9] += ' '+key[-10:]
        lastpage,last,washead = page,x,head
    assert len(wb)==1218
    tp = [[k.split('typeset_')[1],0,'','排印','','',s,'','',k,'','','',''] for k,_,_,_,s in t]
    return result, wb, tp, catalog


def exported(main,wb):
    tri = {r['字']:r['分组'] for r in read('sixth') if not r['取件途径']}
    assert len(tri)==239
    out = []
    for r in main+wb:
        for i in (5,7):
            for j,x in enumerate(r[i],1):
                if x in tri:
                    out.append([x,tri[x],r[3],r[0],LABEL[i-4],j,r[8][i-4] if r[8] else '参',r[9].strip()])
    return sorted(out)


def write(path, head, rows, enc='utf8'):
    with path.open('w',encoding=enc,newline='') as f:
        w = csv.writer(f,delimiter='\t',lineterminator='\n')
        w.writerow(head.split())
        w.writerows(rows)


def run():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('inputs',type=Path)
    p.add_argument('--dest',type=Path)
    p.add_argument('--write',action='store_true',help='Update public location tables only')
    args = p.parse_args()
    main,wb,tp,cat = collate(args.inputs)
    for name,head,rows in [('palm_index','图栏格 图 部位 四栏标记 参校数 附表数 修订 右长 夏长 汉长 左长',cat),
                           ('palm_hits','字 分组 部位 位号 栏 栏内序 状态 栏号',exported(main,wb))]:
        if args.write:
            write(ROOT/'data'/(name+'.tsv'),head,rows)
        assert [list(x.values()) for x in read(name)]==[list(map(str,r))for r in rows]
        print(name,len(rows))
    if not args.dest:
        return
    dest = args.dest.resolve()
    if dest==ROOT or ROOT in dest.parents:
        p.error('Use a private output directory outside this repository.')
    dest.mkdir(parents=True,exist_ok=True)
    rows = main+wb+tp
    write(dest/(NAME+'.tsv'),'位号 图 框 部位 右注 夏词 汉译或原行 左注 标记 栏号 校记 对应 俄影参照 前录',rows,'utf-8-sig')
    def binary(path):
        return base64.b64encode(path.read_bytes()).decode()
    images = ['']+[binary(args.inputs/'zzz'/f'{i:05d}.jpg')for i in range(46)]
    # Optional, higher-resolution IIIF details supplied locally. Each covers the
    # named locus, sometimes together with a neighboring entry.
    patches = {p.stem:binary(p) for p in sorted((args.inputs/'details').glob('*.jpg'))}
    data = json.dumps([rows,images,patches],ensure_ascii=False,separators=(',',':')).replace('<',r'\u003c')
    page = Path(__file__).with_name('pearl.html').read_text('utf8')
    page = page.replace('FONTDATA',binary(ROOT/'assets/NotoSerifTangut.ttf')).replace('LICENSEDATA',(ROOT/'assets/OFL.txt').read_text('utf8'))
    (dest/(NAME+'.html')).write_text(page.replace('EDITIONDATA',data),'utf8')
    print(len(rows), sha256((dest/(NAME+'.tsv')).read_bytes()).hexdigest())


if __name__=='__main__':
    run()
