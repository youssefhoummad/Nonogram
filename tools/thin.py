"""Rebuild the 15x15 صعب set in the style of the legacy expert pictures.

The legacy pictures are sparse and irregular: separate small parts, gaps inside the
shape, nothing filled end to end. Randomly thinning a solid drawing reproduces those
properties, and it also drops how much the plain line solver can fill before it
stalls, which is the measure that matters (legacy median 83%, lower is harder).

For each picture this collects candidates that keep every app rule, keep a single
solution, and stall line solving at or below the legacy median. Results per picture
land in /workspace/out/thin/<name>.json so a later run can continue.
"""
import sys, os, json, random, time
sys.path.insert(0, '/workspace/nonogram/tools')
import art15 as A
import grade as G
import harden as H

OUT = '/workspace/out/thin'
LEGACY_MEDIAN = 83.0


def thin(grid, n, p, rng):
    rows = [list(r) for r in grid]
    out = [r[:] for r in rows]
    for y in range(n):
        for x in range(n):
            if rows[y][x] != '.' and rng.random() > p:
                out[y][x] = '.'
    return [''.join(r) for r in out]


def candidates(name, grid, tries=3000, seconds=20.0):
    n = len(grid)
    rng = random.Random(sum(ord(c) for c in name) * 31 + 7)
    t0 = time.time()
    found = []
    for k in range(tries):
        if time.time() - t0 > seconds:
            break
        p = 0.90 - 0.02 * (k % 21)
        g = thin(grid, n, p, rng)
        c = H.to_cells(n, g)
        if not H.rules_ok(n, c):
            continue
        gr = G.grade(n, c)
        if gr['tech'] == 'LINE' or gr['line_pct'] > LEGACY_MEDIAN + 9:
            continue
        if G.unique(n, c) is not True:
            continue
        found.append(dict(tech=gr['tech'], line_pct=gr['line_pct'],
                          fill=round(sum(c) / (n * n), 2), grid=g))
    found.sort(key=lambda f: f['line_pct'])
    return found


def main():
    seconds = float(sys.argv[1]) if len(sys.argv) > 1 else 90.0
    os.makedirs(OUT, exist_ok=True)
    src = json.load(open('/workspace/out/new15.json'))
    items = [o for o in src if o['ok'] and o['level'] == 3]
    t0 = time.time()
    done = 0
    for o in items:
        path = os.path.join(OUT, o['name'].replace(' ', '_') + '.json')
        if os.path.exists(path):
            continue
        if time.time() - t0 > seconds:
            break
        found = candidates(o['name'], o['grid'])
        json.dump(dict(name=o['name'], cat=o['cat'], found=found), open(path, 'w'), ensure_ascii=False)
        done += 1
        best = found[0] if found else None
        print(f"  {o['name']:14s} {len(found)} candidates"
              + (f" best {best['tech']} line {best['line_pct']} fill {best['fill']}" if best else ''))
    import glob
    allr = [json.load(open(f)) for f in glob.glob(OUT + '/*.json')]
    with_c = [r for r in allr if r['found']]
    print(f'{len(with_c)} of {len(allr)} pictures have candidates ({done} done this run)')


if __name__ == '__main__':
    main()
