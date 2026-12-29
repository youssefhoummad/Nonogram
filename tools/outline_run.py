"""Thin only the interior, keep the outline whole: readable silhouette, hard puzzle."""
import sys, os, json, time, glob, random
sys.path.insert(0, '/workspace/nonogram/tools')
import art15 as A, grade as G, harden as H
import stuck as S

OUT = '/workspace/out/outline'


def thin_outline(grid, n, p_in, rng):
    rows = [list(r) for r in grid]
    out = [r[:] for r in rows]
    for y in range(n):
        for x in range(n):
            if rows[y][x] == '.':
                continue
            if S.is_boundary(rows, y, x, n):
                continue
            if rng.random() > p_in:
                out[y][x] = '.'
    return [''.join(r) for r in out]


def big_share(g):
    cells = {(y, x) for y, r in enumerate(g) for x, ch in enumerate(r) if ch != '.'}
    seen = set(); best = 0
    for c in cells:
        if c in seen:
            continue
        st = [c]; seen.add(c); m = 0
        while st:
            y, x = st.pop(); m += 1
            for dy in (-1, 0, 1):
                for dx in (-1, 0, 1):
                    p = (y + dy, x + dx)
                    if p in cells and p not in seen:
                        seen.add(p); st.append(p)
        best = max(best, m)
    return best / max(len(cells), 1)


def search(name, grid, seconds):
    n = len(grid)
    rng = random.Random(sum(ord(c) for c in name) * 211 + 5)
    t0 = time.time(); found = []
    while time.time() - t0 < seconds:
        p_in = 0.20 + 0.05 * rng.randint(0, 12)
        g = thin_outline(grid, n, p_in, rng)
        c = H.to_cells(n, g)
        if not H.rules_ok(n, c):
            continue
        if S.coverage(grid, g) < 0.70:
            continue
        gr = G.grade(n, c)
        if gr['tech'] not in ('PROBE1', 'PROBE2') or not (15 <= gr['line_pct'] <= 90):
            continue
        if G.unique(n, c, node_cap=8000) is not True:
            continue
        found.append(dict(tech=gr['tech'], line_pct=gr['line_pct'], fill=round(sum(c) / (n * n), 2),
                          cov=round(S.coverage(grid, g), 2), big=round(big_share(g), 2), grid=g))
        if len(found) >= 4:
            break
    return found


def main():
    seconds = float(sys.argv[1]) if len(sys.argv) > 1 else 90.0
    os.makedirs(OUT, exist_ok=True)
    src = json.load(open('/workspace/out/new15.json'))
    items = [o for o in src if o['ok'] and o['level'] == 3]
    t0 = time.time()
    for o in items:
        path = os.path.join(OUT, o['name'].replace(' ', '_') + '.json')
        if os.path.exists(path):
            continue
        if time.time() - t0 > seconds:
            break
        f = search(o['name'], o['grid'], 6.0)
        json.dump(dict(name=o['name'], cat=o['cat'], found=f), open(path, 'w'), ensure_ascii=False)
        print(f"  {o['name']:14s} {len(f)}" + (f" {f[0]['tech']} {f[0]['line_pct']} cov {f[0]['cov']}" if f else ''))
    print('files', len(glob.glob(OUT + '/*.json')))


main()
