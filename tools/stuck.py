"""Harder search for the pictures that plain thinning could not solve uniquely.

Adds structure before thinning (dilation) and keeps cells that have many filled
neighbours, so the shape stays connected enough to have one solution.
"""
import sys, os, json, random, time
sys.path.insert(0, '/workspace/nonogram/tools')
import art15 as A
import grade as G
import harden as H

OUT = '/workspace/out/thin'
CAP = 6000


def dilate(grid, n):
    rows = [list(r) for r in grid]
    out = [r[:] for r in rows]
    for y in range(n):
        for x in range(n):
            if rows[y][x] != '.':
                continue
            for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                yy, xx = y + dy, x + dx
                if 0 <= yy < n and 0 <= xx < n and rows[yy][xx] != '.':
                    out[y][x] = rows[yy][xx]
                    break
    return [''.join(r) for r in out]


def neighbours_filled(rows, y, x, n):
    c = 0
    for dy in (-1, 0, 1):
        for dx in (-1, 0, 1):
            yy, xx = y + dy, x + dx
            if 0 <= yy < n and 0 <= xx < n and rows[yy][xx] != '.':
                c += 1
    return c


def thin_bias(grid, n, p, rng, bias):
    rows = [list(r) for r in grid]
    out = [r[:] for r in rows]
    for y in range(n):
        for x in range(n):
            if rows[y][x] == '.':
                continue
            q = min(1.0, p + bias * neighbours_filled(rows, y, x, n) / 9.0)
            if rng.random() > q:
                out[y][x] = '.'
    return [''.join(r) for r in out]


def is_boundary(rows, y, x, n):
    for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        yy, xx = y + dy, x + dx
        if not (0 <= yy < n and 0 <= xx < n) or rows[yy][xx] == '.':
            return True
    return False


def thin_preserve(grid, n, p_in, p_edge, rng):
    rows = [list(r) for r in grid]
    out = [r[:] for r in rows]
    for y in range(n):
        for x in range(n):
            if rows[y][x] == '.':
                continue
            p = p_edge if is_boundary(rows, y, x, n) else p_in
            if rng.random() > p:
                out[y][x] = '.'
    return [''.join(r) for r in out]


def coverage(g0, g):
    a = {(y, x) for y, r in enumerate(g0) for x, ch in enumerate(r) if ch != '.'}
    b = {(y, x) for y, r in enumerate(g) for x, ch in enumerate(r) if ch != '.'}
    return len(a & b) / max(len(a), 1)


def search_preserve(name, grid, seconds):
    n = len(grid)
    rng = random.Random(sum(ord(c) for c in name) * 57 + 11)
    t0 = time.time()
    found = []
    while time.time() - t0 < seconds:
        p_in = 0.30 + 0.04 * rng.randint(0, 12)
        p_edge = 0.80 + 0.02 * rng.randint(0, 9)
        g = thin_preserve(grid, n, p_in, p_edge, rng)
        c = H.to_cells(n, g)
        if not H.rules_ok(n, c):
            continue
        if coverage(grid, g) < 0.62:
            continue
        gr = G.grade(n, c)
        if gr['tech'] not in ('PROBE1', 'PROBE2') or gr['line_pct'] > 90 or gr['line_pct'] < 18:
            continue
        if G.unique(n, c, node_cap=CAP) is not True:
            continue
        found.append(dict(tech=gr['tech'], line_pct=gr['line_pct'],
                          fill=round(sum(c) / (n * n), 2), grid=g, cov=round(coverage(grid, g), 2), mode='preserve'))
        if len(found) >= 6:
            break
    return found


def search(name, grid, seconds):
    n = len(grid)
    rng = random.Random(sum(ord(c) for c in name) * 101 + 3)
    t0 = time.time()
    found = []
    while time.time() - t0 < seconds:
        mode = rng.choice(('plain', 'dilate', 'bias'))
        base = dilate(grid, n) if mode == 'dilate' else grid
        p = 0.62 + 0.03 * rng.randint(0, 10)
        bias = rng.choice((0.0, 0.2, 0.35)) if mode == 'bias' else 0.0
        g = thin_bias(base, n, p, rng, bias) if bias else thin_bias(base, n, p, rng, 0.0)
        c = H.to_cells(n, g)
        if not H.rules_ok(n, c):
            continue
        gr = G.grade(n, c)
        if gr['tech'] == 'LINE' or gr['line_pct'] > 92 or gr['line_pct'] < 8:
            continue
        if G.unique(n, c, node_cap=CAP) is not True:
            continue
        found.append(dict(tech=gr['tech'], line_pct=gr['line_pct'],
                          fill=round(sum(c) / (n * n), 2), grid=g, mode=mode))
        if len(found) >= 6:
            break
    return found


def main():
    seconds = float(sys.argv[1]) if len(sys.argv) > 1 else 100.0
    src = json.load(open('/workspace/out/new15.json'))
    items = [o for o in src if o['ok'] and o['level'] == 3]
    t0 = time.time()
    for o in items:
        path = os.path.join(OUT, o['name'].replace(' ', '_') + '.json')
        if os.path.exists(path):
            continue
        if time.time() - t0 > seconds:
            break
        found = search(o['name'], o['grid'], 12.0) or search_preserve(o['name'], o['grid'], 20.0)
        if found:
            json.dump(dict(name=o['name'], cat=o['cat'], found=found), open(path, 'w'), ensure_ascii=False)
            print(f"  {o['name']:14s} {len(found)} candidates best {found[0]['tech']} {found[0]['line_pct']}")
        else:
            print(f"  {o['name']:14s} still nothing")


if __name__ == '__main__':
    main()
