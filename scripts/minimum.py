"""Check lower and upper certificates for minimum initial sets. Python 3.10+, no optimiser."""
import argparse
import csv
import gzip
import json
from collections import Counter, defaultdict
from hashlib import sha256
from pathlib import Path

from extend import DIR, PATCH, VALID, read
from seventh import check

U = set(VALID)
LIMITS = dict(A=691, B=684, C=672, D=684, E=665)
MODE_HEAD = '模式 路径 涉字 加案数 单字 分组 最少起字 各轮新增'
ORDER_HEAD = '字 最小解地位 判据 组号 例一起字 轮次 前供 后供 切位'


def strings(path):
    with (DIR.parent / 'legacy' / 'inputs.tsv').open(encoding='utf-8-sig') as f:
        meta = {r['name']: r['sha256'] for r in csv.DictReader(f, delimiter='\t')}
    for name in ('TangutIDS.txt', 'sup.json.gz'):
        assert sha256((path/name).read_bytes()).hexdigest() == meta[name]
    with (path/'TangutIDS.txt').open(encoding='utf-8-sig') as f:
        ids = {r[1]: r[2] for r in csv.reader(f, delimiter='\t') if r}
    with gzip.open(path/'sup.json.gz') as f:
        ids.update({r['char']:r['ids'] for r in json.load(f)['characters'] if r['block']=='supplement'})
    z = {x: ''.join(c for c in ids[x] if 0x18800 <= ord(c) <= 0x18aff) for x in U}
    for x,(old,new) in PATCH.items():
        assert z[x] == old
        z[x] = new
    assert len(z)==5989 and all(z.values())
    return z


def additions(mode):
    current = {r['字']:r['复算组'] for r in read('ninth') if r['途径']}
    ops = {}
    for r in read('ninth_order'):
        x = r['字']
        include = (mode in 'DE' if x not in current else
                   mode in 'CE' or (mode=='B' and current[x]=='留取'))
        if include:
            options = [s.split('@')[0] for s in r['据表'].split()]
            options = [s for s in options if set(s)<=U]
            if options:
                assert x in U and all(x not in s and s for s in options)
                ops[x] = options
    return ops


def segments(s):
    return {s[i:j] for j in range(1,len(s)+1) for i in range(j)}


def lower(block, z, index, ops):
    # A first member would need two distinct donors outside the block,
    # or a complete extra recipe outside it.
    for x in block:
        assert all(block.intersection(s) for s in ops.get(x, ())), (x,block)
        for j in range(1, len(z[x])):
            a = index[z[x][:j]] - block
            b = index[z[x][j:]] - block
            assert not (a and b and len(a | b)>1), (x,block,j)


def expand(seed, z, parts, ops):
    # Two distinct known donors per substring suffice for an unequal pair.
    seen = defaultdict(list)
    left = U - seed
    history = {x:(0,'','','') for x in seed}
    counts = []
    batch = seed
    while left:
        for x in sorted(batch):
            for s in parts[x]:
                if len(seen[s]) < 2:
                    seen[s].append(x)
        batch = set()
        for x in left:
            for j in range(1,len(z[x])):
                a,b = seen[z[x][:j]], seen[z[x][j:]]
                if a and b and a[0] != b[-1]:
                    u,v = a[0],b[-1]
                elif a and b and a[-1] != b[0]:
                    u,v = a[-1],b[0]
                else:
                    continue
                assert u != v and u not in left and v not in left
                history[x] = (len(counts)+1,u,v,j)
                batch.add(x)
                break
            else:
                if any(left.isdisjoint(s) for s in ops.get(x,())):
                    batch.add(x)
        assert batch, sorted(left)[:5]
        left -= batch
        counts.append(len(batch))
    return counts,history


def positions(blocks, extra, witnesses):
    # At equality exactly one member of each disjoint block is present.
    group = {x:i for i,t in blocks.items() for x in t}
    pool = {i:t.copy() for i,t in blocks.items()}
    changed = True
    while changed:
        changed = False
        for t in extra:
            choices = {x for x in t if x in group and x in pool[group[x]]}
            keys = {group[x] for x in choices}
            assert keys
            if len(keys)==1:
                i, = keys
                if pool[i] != choices:
                    pool[i] = choices
                    changed = True
    possible = set.union(*pool.values())
    required = {x for t in pool.values() if len(t)==1 for x in t}
    assert set.union(*witnesses)==possible and set.intersection(*witnesses)==required
    out = {}
    for x in sorted(U):
        i = group.get(x,'')
        label = '必给' if x in required else '可换' if x in possible else '不用'
        reason = ('组外' if not i else '单字闭集' if len(blocks[i])==1 else
                  '交叠限定' if x in required else '组内可选' if x in possible else '交叠排除')
        out[x] = (label,reason,i,'是' if x in witnesses[0] else '')
    return out


def verify(path, save):
    if not __debug__:
        raise RuntimeError('Use Python without -O')
    if path:
        z = strings(path)
        parts = {x:segments(s) for x,s in z.items()}
        index = defaultdict(set)
        for x in U:
            for s in parts[x]:
                index[s].add(x)
    else:
        assert not save, 'Full inputs required for --write'
        published = read('seed_modes')
    modes, order, classes = [], [], {}
    block_rows = read('seed_blocks')
    for mode,limit in LIMITS.items():
        ops = additions(mode)
        blocks, extra = {}, []
        report = [r for r in block_rows if r['模式']==mode]
        seeds = [set() for _ in range(len(report[0]['选择']))]
        for r in report:
            i,t,kind = r['组号'],set(r['成员']),r['性质']
            assert t and t<=U and len(t)==len(r['成员']) and i.startswith(mode)
            if path:
                lower(t,z,index,ops)
            if kind=='交叠':
                assert not r['选择']
                extra.append(t)
                continue
            assert kind==('单字' if len(t)==1 else '分组')
            assert i not in blocks and len(r['选择'])==len(seeds)
            blocks[i] = t
            for w,x in zip(seeds,r['选择']):
                assert x in t
                w.add(x)
        assert len(blocks)==limit and sum(map(len,blocks.values()))==len(set.union(*blocks.values()))
        n = sum(len(t)==1 for t in blocks.values())
        state = positions(blocks,extra,seeds)
        classes[mode] = state
        print(mode,len(seeds),Counter(t[0] for t in state.values()))
        for j,w in enumerate(seeds,1):
            assert len(w)==limit and all(w & t for t in extra)
            if path:
                counts,hist = expand(w,z,parts,ops)
            else:
                counts = list(map(int,published[len(modes)]['各轮新增'].split()))
            assert min(counts)>0 and sum(counts)+limit==len(U)
            modes.append((mode,j,len(ops),sum(map(len,ops.values())),n,limit-n,limit,' '.join(map(str,counts))))
            if mode=='A' and j==1:
                if not path:
                    hist = {r['字']:(int(r['轮次']),r['前供'],r['后供'],r['切位']) for r in read('seed_order')}
                assert U==set(hist) and {x for x,v in hist.items() if v[0]==0}==w
                assert Counter(v[0] for v in hist.values())==dict(enumerate([limit]+counts))
                for x,(d,u,v,k) in sorted(hist.items()):
                    if d:
                        assert u!=v and max(hist[u][0],hist[v][0])<d and int(k)>0
                        if path:
                            assert z[x][:k] in z[u] and z[x][k:] and z[x][k:] in z[v]
                    else:
                        assert not (u or v or k)
                    order.append((x,*state[x],d,u,v,k))
        print(modes[-len(seeds)])
    status = []
    for x in sorted(U):
        row = [s[x][0] for s in classes.values()]
        status.append([x,*row,'是' if set(row)=={'必给'} else ''])
    assert sum(bool(r[-1]) for r in status)==389
    for r in read('basis'):
        if classes['A'][r['代表字']][0]=='必给':
            assert all(t[r['代表字']][1]=='单字闭集' for t in classes.values())
    for t in classes.values():
        assert all(t[x][0]=='必给' for x in '𗑦𘇏')
        assert all(t[x][0]=='不用' for x in '𗁹𗙉𗮋𘚄𗳲𗼶𗔜𘇎')
    check('seed_status','字 A B C D E 五法必给',status,save)
    check('seed_modes',MODE_HEAD,modes,save)
    check('seed_order',ORDER_HEAD,order,save)
    print('形段与闭集已验' if path else '只核公开表间关系')


if __name__=='__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--inputs',type=Path)
    p.add_argument('--write',action='store_true')
    args = p.parse_args()
    verify(args.inputs, args.write)
