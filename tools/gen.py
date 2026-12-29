"""Generator: turn a drawn picture into a valid hard puzzle, or report that it cannot.

Battery, in order:
  1. the picture as drawn
  2. style transforms (lattices / diagonal detail) that raise runs per line
  3. a bounded single-cell repair on each of those

A candidate is accepted only when it keeps every app rule, has one solution, and the
plain line solver cannot finish it (PROBE1 / PROBE2). Results are written per picture
so a later run continues where this one stopped.

  python3 gen.py [seconds] [level]
"""
import sys, os, json, time
sys.path.insert(0, '/workspace/nonogram/tools')
import art15 as A
import grade as G
import harden as H

OUT = '/workspace/out/gen'
MODES = ('or', 'mod3a', 'mod3b', 'diag', 'diag2', 'stripe', 'stripe2')


def transform(grid, n, mode):
    rows = [list(r) for r in grid]
    out = [r[:] for r in rows]
    for y in range(n):
        for x in range(n):
            if rows[y][x] == '.':
                continue
            keep = {
                'or': (x % 2 == 0 or y % 2 == 0),
                'mod3a': (x % 3 != 2 or y % 3 == 0),
                'mod3b': (y % 3 != 2 or x % 3 == 0),
                'diag': ((x + 2 * y) % 3 != 2),
                'diag2': ((2 * x + y) % 3 != 2),
                'stripe': (y % 3 != 2),
                'stripe2': (x % 3 != 2),
            }[mode]
            if not keep:
                out[y][x] = '.'
    return [''.join(r) for r in out]


def accept(n, grid, band=('PROBE1', 'PROBE2')):
    cells = H.to_cells(n, grid)
    if not H.rules_ok(n, cells):
        return None
    gr = G.grade(n, cells)
    if gr['tech'] not in band:
        return None
    if G.unique(n, cells) is not True:
        return None
    return gr


def repair(n, grid, budget=225):
    cells = H.to_cells(n, grid)
    for k, i in enumerate(range(n * n)):
        if k >= budget:
            break
        cand = H.flip(grid, i, n, not cells[i])
        gr = accept(n, cand)
        if gr:
            return cand, gr, i
    return None


def solve_picture(o, seconds):
    n = len(o['grid'])
    t0 = time.time()
    gr = accept(n, o['grid'])
    if gr:
        return dict(ok=True, how='as drawn', tech=gr['tech'], line_pct=gr['line_pct'], grid=o['grid'])
    for mode in MODES:
        if time.time() - t0 > seconds:
            break
        g = transform(o['grid'], n, mode)
        gr = accept(n, g)
        if gr:
            return dict(ok=True, how=mode, tech=gr['tech'], line_pct=gr['line_pct'], grid=g)
        r = repair(n, g)
        if r:
            return dict(ok=True, how=mode + '+repair', tech=r[1]['tech'], line_pct=r[1]['line_pct'], grid=r[0])
    return dict(ok=False)


def main():
    seconds = float(sys.argv[1]) if len(sys.argv) > 1 else 40
    level = int(sys.argv[2]) if len(sys.argv) > 2 else 3
    os.makedirs(OUT, exist_ok=True)
    src = json.load(open('/workspace/out/new15.json'))
    items = [o for o in src if o['ok'] and o['level'] == level]
    t0 = time.time()
    n_ok = n_all = 0
    for o in items:
        path = os.path.join(OUT, f"L{level}_{o['name'].replace(' ', '_')}.json")
        if os.path.exists(path):
            r = json.load(open(path))
            n_all += 1
            n_ok += bool(r.get('ok'))
            continue
        if time.time() - t0 > seconds:
            break
        r = solve_picture(o, 30)
        r.update(name=o['name'], cat=o['cat'])
        json.dump(r, open(path, 'w'), ensure_ascii=False)
        n_all += 1
        n_ok += bool(r.get('ok'))
        print(f"  {o['name']:14s} {'OK ' + r['how'] + ' ' + r['tech'] + ' ' + str(r['line_pct']) if r['ok'] else 'no'}")
    print(f'level {level}: {n_ok} of {n_all} accepted so far ({round(time.time() - t0, 1)}s this run)')


if __name__ == '__main__':
    main()
