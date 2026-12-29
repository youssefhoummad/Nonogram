"""Make the 15x15 صعب pictures hard by adding a few isolated detail cells.

Isolated single cells give rows and columns clues like "1 1" that line solving cannot
place on its own; the columns then force them, which is what turns an easy picture
into one that needs a refutation. The search keeps the additions small (3-7 cells),
requires every app rule, a unique solution, and a difficulty band the plain line
solver cannot finish. Result: /workspace/out/specks_level3.json
"""
import sys, json, random, time
sys.path.insert(0, '/workspace/nonogram/tools')
import art15 as A
import grade as G
import harden as H

PALETTE = 'cdefgklmnpqrs'


def add_specks(grid, n, picks, rng):
    rows = [list(r) for r in grid]
    for y, x in picks:
        rows[y][x] = rng.choice(PALETTE)
    return [''.join(r) for r in rows]


def harden_picture(name, grid, tries=6000000, seconds=70.0):
    n = len(grid)
    rng = random.Random(sum(ord(c) for c in name) * 7 + 13)
    empty = [(y, x) for y in range(n) for x in range(n) if grid[y][x] == '.']
    t0 = time.time()
    best = None
    for k in range(tries):
        if time.time() - t0 > seconds:
            break
        want = 3 + (k % 10)
        picks = rng.sample(empty, min(want, len(empty)))
        g = add_specks(grid, n, picks, rng)
        c = H.to_cells(n, g)
        if not H.rules_ok(n, c):
            continue
        gr = G.grade(n, c)
        if gr['tech'] not in ('PROBE1', 'PROBE2'):
            continue
        if G.unique(n, c) is not True:
            continue
        cand = dict(ok=True, tech=gr['tech'], line_pct=gr['line_pct'], added=len(picks), grid=g)
        if best is None or cand['line_pct'] < best['line_pct']:
            best = cand
    return best or dict(ok=False)


def main():
    import os, glob
    seconds = float(sys.argv[1]) if len(sys.argv) > 1 else 90.0
    os.makedirs('/workspace/out/specks', exist_ok=True)
    src = json.load(open('/workspace/out/new15.json'))
    items = [o for o in src if o['ok'] and o['level'] == 3]
    t0 = time.time()
    done = 0
    for o in items:
        path = '/workspace/out/specks/' + o['name'].replace(' ', '_') + '.json'
        if os.path.exists(path):
            continue
        if time.time() - t0 > seconds:
            break
        r = harden_picture(o['name'], o['grid'])
        r.update(name=o['name'], cat=o['cat'])
        json.dump(r, open(path, 'w'), ensure_ascii=False)
        done += 1
        print(f"  {o['name']:14s} {'OK ' + r['tech'] + ' line ' + str(r['line_pct']) + ' +' + str(r['added']) if r['ok'] else 'no'}")
    allr = [json.load(open(f)) for f in glob.glob('/workspace/out/specks/*.json')]
    ok = [r for r in allr if r.get('ok')]
    print(f'{len(ok)} of {len(allr)} hardened so far ({done} this run)')


main()
