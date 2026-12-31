import sys, json, os
sys.path.insert(0,'/workspace/nonogram/tools')
import scene as SC
import scenes_proof as P

ALL=[P.S1,P.S2,P.S3,P.S4,P.S5]
a=int(sys.argv[1]); b=int(sys.argv[2]); secs=float(sys.argv[3]) if len(sys.argv)>3 else 12.0
for i in range(a,b):
    sc=ALL[i]
    out_path=f'/workspace/out/proof5_{i}.json'
    if os.path.exists(out_path):
        d=json.load(open(out_path)); print(f"{sc['name']:10s} cached {d['tech']} {d['line_pct']} fill {d['fill']}", flush=True); continue
    best, restarts = SC.tune(sc, seconds=secs)
    if best is None:
        bset=SC.ink_cells(sc); g=SC.measure(bset)
        print(f"{sc['name']:10s} no in-band pattern ({restarts} restarts); ink only {g['tech']} {g['line_pct']} fill {g['fill']} unique {g['unique']}", flush=True)
        json.dump(dict(name=sc['name'], cat=sc['cat'], tech=g['tech'], line_pct=g['line_pct'],
                       fill=g['fill'], extra=0, bits=sorted(bset)), open(out_path,'w'), ensure_ascii=False)
        continue
    bset={(y,x) for (y,x) in best['bits']}
    m=SC.measure(bset)
    print(f"{sc['name']:10s} {best['tech']} line_pct {best['line_pct']:5.1f} fill {best['fill']} "
          f"colours {len(sc['palette'])} ink {len(SC.ink_cells(sc))} extra {best['extra']} unique {m['unique']} restarts {restarts}", flush=True)
    json.dump(dict(name=sc['name'], cat=sc['cat'], tech=best['tech'], line_pct=best['line_pct'],
                   fill=best['fill'], extra=best['extra'], bits=sorted(bset)), open(out_path,'w'), ensure_ascii=False)
print('done', a, b, flush=True)
