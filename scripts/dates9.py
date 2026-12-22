"""Extend the attested-letter experiment to the two- and three-donor paths."""
import argparse
from pathlib import Path
from lineage import read, check
LEFT={r['字'] for r in read('eighth') if not r['途径']}


def dated(path,save):
    from lineage import attested_columns
    cols=attested_columns(path)
    drops={r['字']:r['供字']for r in read('ninth') if r['途径']}
    order={r['字']:[p.split('@')[0]for p in r['据表'].split()]for r in read('ninth_order') if r['据表']}
    focus=set(''.join(x+y for x,y in drops.items())) | {r['代表字']for r in read('basis')[65:]}
    focus.update(''.join(r['字']+r['后字']for r in read('indica_compete')))
    check('ninth_locations','字 凉州录段 珠正文夏词 珠正文左注 俄影夏词 俄影左注',
          [[x,*[','.join(col.get(x,()))for col in cols]]for x in sorted(focus)],save)
    a,b,c,d,e=map(set,cols)
    assert len(a)==614 and len(b|c|d|e)==1511
    rows=[]
    for label,S in [('碑',a),('正文夏',b),('正文左',c),('正文合',b|c),('俄影合',d|e),('珠合',b|c|d|e),('碑与珠',a|b|c|d|e)]:
        known=set(S)
        steps=[]
        while True:
            new={x for x,g in order.items()if any(set(s)<=known for s in g)}-known
            if not new:break
            steps.append(len(new))
            known.update(new)
        ts=known-S
        rows.append([label,len(S),len(S&LEFT),len(ts),'+'.join(map(str,steps)),
                      ''.join(sorted(ts&LEFT)),''.join(sorted(x for x,y in drops.items() if set(y)<=S))])
    print(rows)
    check('ninth_dates','取材 已知字 余组见字 另排 逐层 新案另排 新案全供字可见',rows,save)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--inputs',type=Path,required=True)
    p.add_argument('--write',action='store_true')
    a=p.parse_args()
    if not __debug__:
        p.error('Keep assertions enabled.')
    dated(a.inputs,a.write)
