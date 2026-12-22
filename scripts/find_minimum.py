"""Rediscover matching lower and upper bounds without reading the seed_* tables.

This search is sufficient for the five published models. It makes no claim
that arbitrary systems admit equally sharp disjoint lower certificates.
"""
import argparse
import random
from collections import defaultdict
from functools import lru_cache
from pathlib import Path

from minimum import additions, segments, strings, expand, lower


def cover(blocks, weight):
    """Solve the finite hitting and disjoint packing problems on known blocks."""
    hits = defaultdict(int)
    for i, t in enumerate(blocks):
        for x in t:
            hits[x] |= 1 << i
    near = [0] * len(blocks)
    for i,t in enumerate(blocks):
        for x in t:
            near[i] |= hits[x]

    def indices(bits):
        while bits:
            yield (bits & -bits).bit_length()-1
            bits &= bits-1

    def pivot(bits):
        comp = bits & -bits
        fringe = comp
        while fringe:
            new = 0
            for i in indices(fringe):
                new |= near[i] & bits
            fringe = new & ~comp
            comp |= fringe
        return comp, min(indices(comp),key=lambda i:(near[i]&bits).bit_count())

    @lru_cache(None)
    def select(bits):
        if not bits:
            return ''
        part,i = pivot(bits)
        if part != bits:
            return select(part)+select(bits ^ part)
        # Two choices hitting identical blocks are interchangeable at this step.
        options = {hits[x]&bits:x for x in sorted(blocks[i],key=weight)}
        choices = [t for t in options if not any(t!=w and t&w==t for w in options)]
        return min((options[t]+select(bits^t) for t in
                    sorted(choices,key=int.bit_count,reverse=True)),key=len)

    @lru_cache(None)
    def pack(bits):
        if not bits:
            return []
        part,i = pivot(bits)
        if part != bits:
            return pack(part)+pack(bits^part)
        with_i = [i]+pack(bits & ~near[i])
        # A vertex with at most one neighbour can replace that neighbour.
        if (bits&near[i]).bit_count()<=2:
            return with_i
        return max(with_i,pack(bits^(1<<i)),key=len)

    mask = (1<<len(blocks))-1
    return set(select(mask)), [blocks[i] for i in pack(mask)]


def discover(z, mode, initial=frozenset(), extra=None):
    ops = additions(mode) | (extra or {})
    assert initial <= z.keys()
    index = defaultdict(set)
    parts = {x:segments(s) for x,s in z.items()}
    for x in z:
        for p in parts[x]:
            index[p].add(x)
    sources = defaultdict(list)
    required = {}
    for x,s in z.items():
        for j in range(1,len(s)):
            a,b = index[s[:j]]-{x}, index[s[j:]]-{x}
            if a and b and len(a|b)>1:
                sources[x].append((a,b))
                # Only sides of size <= 2 can force a particular donor.
                fixed = set()
                for y in (a if len(a)<=2 else set()) | (b if len(b)<=2 else set()):
                    if not a-{y} or not b-{y} or len((a|b)-{y})<2:
                        fixed.add(y)
                required[x] = required.get(x,fixed) & fixed

    def possible(x, blocked):
        if any(blocked.isdisjoint(t) for t in ops.get(x,())):
            return True
        for a,b in sources[x]:
            if len(a)>len(blocked)+1:
                if b-blocked:
                    return True
            elif len(b)>len(blocked)+1:
                if a-blocked:
                    return True
            elif a-blocked and b-blocked and len((a|b)-blocked)>1:
                return True
        return False

    def residue(blocked):
        while True:
            remove = {x for x in blocked if possible(x,blocked)}
            if not remove:
                return frozenset(blocked)
            blocked = blocked-remove

    def shrink(rest):
        rng = random.Random(553)
        while rest:
            t = rest
            for x in rng.sample(sorted(t),len(t)):
                if x in t and (r:=residue(t-{x})):
                    t = r
            yield t
            rest = residue(rest-t)

    def minimal(groups):
        out = []
        for t in sorted(groups,key=lambda t:(len(t),sorted(t))):
            if not any(u<=t for u in out):
                out.append(t)
        return out

    def weight(x):
        return len(required.get(x,())), sum(1/len(index[p]) for p in sorted(parts[x])),x

    roots = {x for x in z if not sources[x] and x not in ops}
    roots |= set(initial)
    groups = {frozenset(t) for t in index.values() if t.isdisjoint(roots)}
    groups.update(frozenset((x,y)) for x in required for y in required[x]
                  if x in required.get(y,()) and x not in roots and y not in roots)
    blocks = minimal(t for t in groups if not any(possible(x,t) for x in t))
    for _ in range(40):
        start,packing = cover(blocks,weight)
        start.update(roots)
        rest = residue(z.keys()-start)
        print(mode,'lower',len(roots)+len(packing),'selected',len(start),'missing',len(rest))
        if not rest:
            disjoint = packing+[{x} for x in roots]
            assert len(disjoint)==len(set.union(set(),*disjoint) & start)==len(start)
            assert sum(map(len,disjoint))==len(set.union(set(),*disjoint))
            for t in disjoint:
                if t.isdisjoint(initial):
                    lower(t,z,index,ops)
                else:
                    assert len(t)==1
            counts,_ = expand(start,z,parts,ops)
            print(mode,'minimum',len(start),'one schedule',counts)
            return start,packing,roots,counts
        blocks = minimal(set(blocks)|set(shrink(rest)))
    raise ValueError('Search did not reach equality')


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Use Python without -O')
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--inputs',type=Path,required=True)
    p.add_argument('--mode',choices=list('ABCDE')+['all'],default='A')
    args = p.parse_args()
    z = strings(args.inputs)
    for mode in ('ABCDE' if args.mode=='all' else args.mode):
        discover(z,mode)
