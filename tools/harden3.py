"""Hill-climbing search that turns a drawn picture into a valid hard puzzle.

The picture is the anchor: only small cell changes are allowed, so the figure stays
recognisable. A candidate is scored by, in order: the app rules, a unique solution,
and the difficulty band the plain line solver cannot finish.

  python3 harden3.py <module> <seconds-per-figure> [names...]
"""
import sys, time, json, os
sys.path.insert(0, '/workspace/nonogram/tools')
import art15 as A
import grade as G
import harden as H

BAND = ('PROBE1', 'PROBE2')


def assess(n, grid):
    cells = H.to_cells(n, grid)
    if not H.rules_ok(n, cells):
        return None
    gr = G.grade(n, cells)
    if gr['tech'] not in BAND:
        return None
    if G.unique(n, cells) is not True:
        return None
    return gr


def near_cells(n, cells):
    out = []
    for i in range(n * n):
        if cells[i]:
            out.append(i)
        elif any(cells[k] for k in H.neighbours(i, n)):
            out.append(i)
    return out


def climb(n, grid, seconds):
    cells = H.to_cells(n, grid)
    cands = near_cells(n, cells)
    t0 = time.time()
    best = None
    tried = 0
    while time.time() - t0 < seconds:
        i = cands[(tried * 7 + tried // 3) % len(cands)]
        j = cands[(tried * 13 + 5) % len(cands)]
        tried += 1
        g = H.flip(grid, i, n, not cells[i])
        if j != i:
            g = H.flip(g, j, n, not cells[j])
        r = assess(n, g)
        if r:
            best = (g, r, (i, j))
            break
    return best, tried


def main():
    mod = __import__('figs.' + sys.argv[1], fromlist=['FIGS'])
    seconds = float(sys.argv[2])
    want = sys.argv[3:]
    os.makedirs('/workspace/out/hard3', exist_ok=True)
    for name, cat, lvl, full, fn in mod.FIGS:
        if want and name not in want:
            continue
        grid = A.rows(fn())
        n = len(grid)
        t0 = time.time()
        r = assess(n, grid)
        if r:
            print(f'{name:12s} ok as drawn {r["tech"]} {r["line_pct"]}')
            best = (grid, r, None)
        else:
            best, tried = climb(n, grid, seconds)
            print(f'{name:12s} {"found " + best[1]["tech"] + " " + str(best[1]["line_pct"]) if best else "none"} '
                  f'({tried} tries, {round(time.time() - t0, 1)}s)')
        if best:
            json.dump(dict(name=name, cat=cat, level=lvl, full=full, tech=best[1]['tech'],
                           line_pct=best[1]['line_pct'], grid=best[0], changes=best[2]),
                      open(f'/workspace/out/hard3/{name}.json', 'w'), ensure_ascii=False)


if __name__ == '__main__':
    main()
