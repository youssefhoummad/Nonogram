"""Sweep the number of scattered extra cells: some density always lands mid-band."""
import sys, json, os, random, time
sys.path.insert(0,'/workspace/nonogram/tools')
import scene as SC, grade as G

def sweep(sc, seconds=10.0, lo=62.0, hi=80.0, target=72.0, seed_off=0):
    rng=random.Random(sum(ord(c) for c in sc['name'])*65537+11+seed_off*7919)
    ink=SC.ink_cells(sc)
    flat=[(y,x) for y in range(15) for x in range(15) if (y,x) not in ink]
    t0=time.time(); best=None
    ks=list(range(18, min(len(flat), 120), 3))
    while time.time()-t0<seconds:
        rng.shuffle(ks)
        for k in ks:
            b=set(ink)|set(rng.sample(flat,k))
            if not (0.30*225<=len(b)<=0.66*225): continue
            if not SC.rules(15,b): continue
            g=G.grade(15, SC.cells_from(b))
            if g['tech'] not in ('PROBE1','PROBE2') or not (lo<=g['line_pct']<=hi): continue
            if G.unique(15, SC.cells_from(b), node_cap=6000) is not True: continue
            cand=(b,g)
            if best is None or abs(g['line_pct']-target)<abs(best[1]['line_pct']-target): best=cand
            break
        if best and abs(best[1]['line_pct']-target)<=5: break
    return best
