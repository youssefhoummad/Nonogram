"""Resumable difficulty hardening for 15x15 pictures.

For each picture: search small cell changes that keep the solution unique, keep
every app rule, and land the puzzle in a target difficulty band. Results are
written one file per picture so a later run can pick up where this one stopped.

  python3 harden2.py <level> [--limit N] [--band probep1|probep2]
"""
import sys, os, json, time
sys.path.insert(0, '/workspace/nonogram/tools')
import art15 as A
import grade as G
import harden as H

OUT = '/workspace/out/hardened'
STATE = '/workspace/out/new15.json'


def load_items(level):
    src = json.load(open(STATE))
    return [o for o in src if o['ok'] and o['level'] == level]


def done_path(name, level):
    safe = name.replace('/', '_').replace(' ', '_')
    return os.path.join(OUT, f'L{level}_{safe}.json')


def rank_tech(t):
    return {'PROBE2': 0, 'PROBE1': 1}.get(t, 9)


def evaluate(n, grid, cells):
    g = G.grade(n, cells)
    return g


def search(grid, n, band, seeds_max=10, second_cap=None):
    """Two-cell search. Returns (grid, grade, changes) or None."""
    cells = H.to_cells(n, grid)
    base = G.grade(n, cells)
    if base['tech'] != 'LINE' and (band == 'any' or rank_tech(base['tech']) <= rank_tech(band)):
        return grid, base, []
    # seeds: one change that already breaks line solving
    seeds = []
    order = list(range(n * n))
    for i in order:
        cand = H.flip(grid, i, n, cells[i] is False)
        cc = H.to_cells(n, cand)
        if not H.rules_ok(n, cc):
            continue
        g = G.grade(n, cc)
        if g['tech'] == 'LINE':
            continue
        seeds.append((g['line_pct'], i, cand, cc))
    seeds.sort(key=lambda s: s[0])
    seeds = seeds[:seeds_max]
    found = []
    for _, i, cand, cc in seeds:
        for j in range(n * n):
            if j == i:
                continue
            cand2 = H.flip(cand, j, n, cc[j] is False)
            c2 = H.to_cells(n, cand2)
            if not H.rules_ok(n, c2):
                continue
            g = G.grade(n, c2)
            if g['tech'] == 'LINE' or g['tech'] == 'DEEP':
                continue
            if band == 'probep2' and g['tech'] != 'PROBE2':
                continue
            if A.count_solutions(c2) != 1:
                continue
            found.append((rank_tech(g['tech']), g['line_pct'], cand2, g, [i, j]))
    if not found:
        return None
    found.sort(key=lambda f: (f[0], f[1]))
    _, _, best, g, ch = found[0]
    return best, g, ch


def main():
    level = int(sys.argv[1])
    limit = int(sys.argv[2]) if len(sys.argv) > 2 else 8
    band = sys.argv[3] if len(sys.argv) > 3 else ('probep2' if level == 4 else 'any')
    os.makedirs(OUT, exist_ok=True)
    items = load_items(level)
    todo = [o for o in items if not os.path.exists(done_path(o['name'], level))]
    print(f'level {level}: {len(items)} pictures, {len(todo)} still to do, band {band}')
    t0 = time.time()
    n_done = 0
    for o in todo:
        if n_done >= limit or time.time() - t0 > 100:
            break
        n = len(o['grid'])
        res = search(o['grid'], n, band)
        if res is None:
            rec = dict(name=o['name'], cat=o['cat'], ok=False, tech='LINE', line_pct=100.0, grid=o['grid'], changes=[])
            print(f"  {o['name']:14s} no change found (needs a redraw)")
        else:
            grid, g, ch = res
            rec = dict(name=o['name'], cat=o['cat'], ok=True, tech=g['tech'], line_pct=g['line_pct'], grid=grid, changes=ch)
            print(f"  {o['name']:14s} {g['tech']:7s} line {g['line_pct']:5.1f} changes {len(ch)}")
        json.dump(rec, open(done_path(o['name'], level), 'w'), ensure_ascii=False)
        n_done += 1
    print(f'processed {n_done} in {round(time.time() - t0, 1)}s')


if __name__ == '__main__':
    main()
