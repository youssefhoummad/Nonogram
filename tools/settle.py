"""Move a pattern's line_pct toward the band from either side by toggling single cells."""
import sys, json, os, random, time
sys.path.insert(0,'/workspace/nonogram/tools')
import scene as SC, grade as G

def settle(sc, bset, target=72.0, seconds=10.0, lo=55.0, hi=82.0, maxjump=9.0):
    rng=random.Random(sum(ord(c) for c in sc['name'])*31337+7)
    cur=set(bset); g=SC.measure(cur); t0=time.time()
    while time.time()-t0<seconds:
        if abs(g['line_pct']-target)<=4: break
        cells=[(y,x) for y in range(15) for x in range(15)]
        rng.shuffle(cells)
        moved=False
        for p in cells[:60]:
            cand = (cur-{p}) if p in cur else (cur|{p})
            if not (0.30*225<=len(cand)<=0.66*225): continue
            if not SC.rules(15,cand): continue
            gg=G.grade(15, SC.cells_from(cand))
            if gg['tech'] not in ('PROBE1','PROBE2') or not (lo<=gg['line_pct']<=hi): continue
            if abs(gg['line_pct']-target) >= abs(g['line_pct']-target): continue
            if abs(gg['line_pct']-g['line_pct'])>maxjump: continue
            if G.unique(15, SC.cells_from(cand), node_cap=6000) is not True: continue
            cur=cand; g=gg; moved=True; break
        if not moved: break
    return cur,g
