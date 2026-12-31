import sys, json, os
sys.path.insert(0,'/workspace/nonogram/tools')
import scene as SC, scenes_all as A
CACHE='/workspace/out/scenes50'
os.makedirs(CACHE, exist_ok=True)
a=int(sys.argv[1]); b=int(sys.argv[2]); secs=float(sys.argv[3]) if len(sys.argv)>3 else 12.0
target=float(sys.argv[4]) if len(sys.argv)>4 else 74.0
for sc in A.SCENES[a:b]:
    path=os.path.join(CACHE, sc['name'].replace(' ','_')+'.json')
    if os.path.exists(path):
        d=json.load(open(path)); print(f"{sc['name']:10s} cached {d['tech']} {d['line_pct']} fill {d['fill']}", flush=True); continue
    best, tries = SC.tune(sc, seconds=secs, target=target)
    if best is None:
        bset=SC.ink_cells(sc); g=SC.measure(bset)
        print(f"{sc['name']:10s} FAIL ({tries}) ink {g['tech']} {g['line_pct']} fill {g['fill']} unique {g['unique']}", flush=True)
        json.dump(dict(name=sc['name'], cat=sc['cat'], tech=g['tech'], line_pct=g['line_pct'],
                       fill=g['fill'], extra=0, bits=sorted(bset), ok=False), open(path,'w'), ensure_ascii=False)
        continue
    bset={(y,x) for (y,x) in best['bits']}
    bset, g2 = SC.deepen(sc, bset, seconds=5.0, target=target)
    best['line_pct']=g2['line_pct']; best['tech']=g2['tech']; best['bits']=sorted(bset)
    best['fill']=round(len(bset)/225,2); best['extra']=len(bset-SC.ink_cells(sc))
    m=SC.measure(bset)
    print(f"{sc['name']:10s} {best['tech']} line_pct {best['line_pct']:5.1f} fill {best['fill']} "
          f"colours {len(sc['palette'])} ink {len(SC.ink_cells(sc))} extra {best['extra']} unique {m['unique']}", flush=True)
    json.dump(dict(name=sc['name'], cat=sc['cat'], tech=best['tech'], line_pct=best['line_pct'],
                   fill=best['fill'], extra=best['extra'], bits=sorted(bset), ok=True), open(path,'w'), ensure_ascii=False)
print('done', a, b, flush=True)
