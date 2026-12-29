"""Harden the shipped 15x15 level-3 grids from new15.json and check every rule."""
import sys, json
sys.path.insert(0, '/workspace/nonogram/tools')
import art15 as A, grade as G, harden as H

def main():
    src = json.load(open('/workspace/out/new15.json'))
    level = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    items = [o for o in src if o['ok'] and o['level'] == level]
    out, bad = [], []
    for o in items:
        n = len(o['grid'])
        cells = H.to_cells(n, o['grid'])
        g0 = G.grade(n, cells)
        if g0['tech'] != 'LINE':
            out.append(dict(name=o['name'], cat=o['cat'], tech=g0['tech'], line_pct=g0['line_pct'], flips=0, grid=o['grid']))
            print(f"{o['name']:14s} keep {g0['tech']} {g0['line_pct']}")
            continue
        ng, g, trace = H.harden(n, o['grid'])
        cells2 = H.to_cells(n, ng)
        unique = A.count_solutions(cells2) == 1
        ok = g['tech'] in ('PROBE1', 'PROBE2') and unique and H.rules_ok(n, cells2)
        rec = dict(name=o['name'], cat=o['cat'], tech=g['tech'], line_pct=g['line_pct'], flips=len(trace) - 1, grid=ng, unique=unique)
        (out if ok else bad).append(rec)
        print(f"{o['name']:14s} {'OK ' if ok else 'BAD'} {g['tech']:7s} line {g['line_pct']:5.1f} flips {len(trace)-1} unique={unique}")
    json.dump(dict(ok=out, bad=bad), open(f'/workspace/out/hardened_level{level}.json', 'w'), ensure_ascii=False)
    print('ok', len(out), 'bad', len(bad))

main()
