"""Raise the measured difficulty of a drawn picture without changing the figure.

The line solver is what makes a puzzle feel trivial, so the loop keeps the single
cell flip that leaves the line solver with the least it can fill, as long as the
picture still passes every app rule. Run: python3 harden.py <module> [level]
"""
import sys, json
sys.path.insert(0, '/workspace/nonogram/tools')
import art15 as A
import grade as G

MAJ = '123456789abcdefghijklmnopqrstuvwxyz'


def to_cells(n, grid):
    return [ch != '.' for row in grid for ch in row]


def neighbours(i, n):
    y, x = divmod(i, n)
    for dy in (-1, 0, 1):
        for dx in (-1, 0, 1):
            if dy == 0 and dx == 0:
                continue
            ny, nx = y + dy, x + dx
            if 0 <= ny < n and 0 <= nx < n:
                yield ny * n + nx


def add_colour(grid, i, n):
    y, x = divmod(i, n)
    counts = {}
    for k in neighbours(i, n):
        ch = grid[k // n][k % n]
        if ch != '.':
            counts[ch] = counts.get(ch, 0) + 1
    if not counts:
        return '1'
    return max(counts.items(), key=lambda kv: kv[1])[0]


def flip(grid, i, n, add):
    rows = [list(r) for r in grid]
    y, x = divmod(i, n)
    if add:
        rows[y][x] = add_colour(grid, i, n)
    else:
        rows[y][x] = '.'
    return [''.join(r) for r in rows]


def rules_ok(n, cells):
    """Everything the app's own tests demand except solvability."""
    if not (0.30 * n * n <= sum(cells) <= 0.66 * n * n):
        return False
    for y in range(n):
        if not any(cells[y * n:(y + 1) * n]):
            return False
    for x in range(n):
        if not any(cells[y * n + x] for y in range(n)):
            return False
    sv = all(cells[y * n + x] == cells[y * n + n - 1 - x] for y in range(n) for x in range(n))
    sh = all(cells[y * n + x] == cells[(n - 1 - y) * n + x] for y in range(n) for x in range(n))
    return not (sv or sh)


def harden(n, grid, want=('PROBE1', 'PROBE2'), steps=40, touch=0.30):
    cur = grid
    cells = to_cells(n, cur)
    g = G.grade(n, cells)
    trace = [('start', g['tech'], g['line_pct'])]
    for _ in range(steps):
        if g['tech'] != 'LINE':
            break
        base_line = g['line_pct']
        best = None
        for i in range(n * n):
            add = cells[i] is False
            cand = flip(cur, i, n, add)
            cc = to_cells(n, cand)
            if not rules_ok(n, cc):
                continue
            gg = G.grade(n, cc)
            if gg['tech'] == 'LINE' and gg['line_pct'] >= base_line:
                continue
            if gg['tech'] == 'DEEP':
                continue
            rank = {'PROBE2': 0, 'PROBE1': 1}.get(gg['tech'], 9)
            key = (gg['tech'] != 'LINE', -rank, -gg['line_pct'])
            if best is None or key > best[0]:
                best = (key, cand, cc, gg)
        if best is None:
            break
        _, cur, cells, g = best
        trace.append(('flip', g['tech'], g['line_pct']))
    return cur, g, trace


def main():
    mod = __import__('figs.' + sys.argv[1], fromlist=['FIGS'])
    level = int(sys.argv[2]) if len(sys.argv) > 2 else 3
    out = []
    for name, cat, lvl, full, fn in mod.FIGS:
        if lvl != level:
            continue
        grid = A.rows(fn())
        cells = to_cells(len(grid), grid)
        if G.grade(len(grid), cells)['tech'] != 'LINE':
            continue
        new_grid, g, trace = harden(len(grid), grid)
        flips = len(trace) - 1
        out.append(dict(name=name, tech=g['tech'], line_pct=g['line_pct'], flips=flips, grid=new_grid))
        print(f'{name:14s} {g["tech"]:7s} line {g["line_pct"]:5.1f} flips {flips}')
    json.dump(out, open(f'/workspace/out/hardened_{sys.argv[1]}_{level}.json', 'w'), ensure_ascii=False)


if __name__ == '__main__':
    main()
