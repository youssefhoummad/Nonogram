"""Detailed 15x15 scenes in the legacy expert style: full-colour artwork + a hard binary pattern.

The artwork (colour of every cell) is what the win screen and the thumbnails draw; the binary
pattern is what the puzzle plays. The two are decoupled on purpose: the legacy expert pictures
scatter their hard cells through flat colour regions, so the artwork stays clean and detailed
while the pattern stays hard. Same trick here: 'ink' letters are the drawing, the tuner scatters
extra filled cells only through 'flat' letters, where they cost the artwork nothing.
"""
import sys, os, json, random, time
sys.path.insert(0, '/workspace/nonogram/tools')
import grade as G, harden as H
from PIL import Image, ImageDraw

N = 15
PALETTES = {}


def hexc(h):
    return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))


TEMPLATES = {}


def load(sc):
    if 'art' in sc:
        art = [list(r) for r in sc['art'].strip('\n').split('\n')]
    else:
        art = [list(r) for r in TEMPLATES[sc['bg']]]
        for (px, py, patch) in sc.get('patches', []):
            for dy, row in enumerate(patch.strip('\n').split('\n')):
                for dx, ch in enumerate(row):
                    if ch == '.':
                        continue
                    yy, xx = py + dy, px + dx
                    if 0 <= yy < N and 0 <= xx < N:
                        art[yy][xx] = ch
    assert len(art) == N and all(len(r) == N for r in art), (sc['name'], [len(r) for r in art])
    # texture: speckle flat regions with a shade of the same colour, so no region is a flat block
    def tex(x, y, pct, seed):
        h = (x * 73856093 ^ y * 19349663 ^ seed * 83492791) & 0xFFFFFFFF
        return (h % 100) < pct
    for (base, shade, pct, seed) in sc.get('texture', []):
        for y in range(N):
            for x in range(N):
                if art[y][x] == base and tex(x, y, pct, seed):
                    art[y][x] = shade
    pal = sc['palette']
    for ch in sorted(set(''.join(''.join(r) for r in art))):
        assert ch in pal, (sc['name'], 'missing colour for', ch)
    return [''.join(r) for r in art]


def ink_cells(sc):
    art = load(sc)
    ink = set(sc['ink'])
    return {(y, x) for y in range(N) for x in range(N) if art[y][x] in ink}


def cells_from(bset):
    return [((y, x) in bset) for y in range(N) for x in range(N)]


def rules(n, bset):
    return H.rules_ok(n, cells_from(bset))


def measure(bset):
    c = cells_from(bset)
    g = G.grade(N, c)
    g['fill'] = round(sum(c) / (N * N), 2)
    g['unique'] = G.unique(N, c, node_cap=8000)
    return g


def tune(sc, seconds=20.0, want=('PROBE1', 'PROBE2'), lo=15, hi=90, target=74):
    """Keep the drawing's ink, scatter extra cells through the flat colours (invisible in the
    artwork) and allow a few ink cells to go, until the pattern measures in the band with one
    solution. Extra cells land only on flat letters, so the picture is untouched."""
    rng = random.Random(sum(ord(ch) for ch in sc['name']) * 7919 + 3)
    ink = ink_cells(sc)
    flat = [(y, x) for y in range(N) for x in range(N) if (y, x) not in ink]
    ink_l = sorted(ink)
    lo_cells, hi_cells = int(0.30 * N * N), int(0.66 * N * N)
    t0 = time.time()
    best = None
    tries = 0
    while time.time() - t0 < seconds:
        tries += 1
        k_add = rng.randrange(2, min(len(flat), hi_cells - len(ink)) + 1)
        k_rem = rng.randrange(0, min(5, len(ink_l)))
        b = set(ink) | set(rng.sample(flat, k_add))
        if k_rem:
            b -= set(rng.sample(ink_l, k_rem))
        if not (lo_cells <= len(b) <= hi_cells) or not rules(N, b):
            continue
        g = G.grade(N, cells_from(b))
        if g['tech'] not in want or not (lo <= g['line_pct'] <= hi):
            continue
        if G.unique(N, cells_from(b), node_cap=6000) is not True:
            continue
        cand = dict(bits=sorted(b), tech=g['tech'], line_pct=g['line_pct'],
                    fill=round(len(b) / (N * N), 2), extra=len(b - ink), removed=k_rem, tries=tries)
        if best is None or abs(cand['line_pct'] - target) < abs(best['line_pct'] - target):
            best = cand
        if abs(best['line_pct'] - target) <= 4:
            break
    return best, tries


def deepen(sc, bset, seconds=5.0, want=('PROBE1', 'PROBE2'), lo=15, hi=90, target=74):
    """Push an in-band pattern deeper (lower line_pct) by dropping cells that stay unique."""
    rng = random.Random(sum(ord(ch) for ch in sc['name']) * 104729 + 17)
    t0 = time.time()
    cur = set(bset)
    g = G.grade(N, cells_from(cur))
    while time.time() - t0 < seconds:
        if abs(g['line_pct'] - target) <= 3:
            break
        order = sorted(cur)
        rng.shuffle(order)
        moved = False
        for p in order[:40]:
            cand = cur - {p}
            if len(cand) < 0.30 * N * N or not rules(N, cand):
                continue
            gg = G.grade(N, cells_from(cand))
            if gg['tech'] not in want or not (lo <= gg['line_pct'] <= hi):
                continue
            if gg['line_pct'] >= g['line_pct']:
                continue
            if G.unique(N, cells_from(cand), node_cap=6000) is not True:
                continue
            cur = cand; g = gg; moved = True
            break
        if not moved:
            break
    return cur, g


def art_image(sc, cell=20):
    art = load(sc)
    pal = {k: hexc(v) for k, v in sc['palette'].items()}
    im = Image.new('RGB', (N * cell, N * cell), 'white')
    d = ImageDraw.Draw(im)
    for y in range(N):
        for x in range(N):
            d.rectangle([x * cell, y * cell, x * cell + cell - 1, y * cell + cell - 1], fill=pal[art[y][x]])
    return im


def board_image(bset, cell=20, paper='#F6F8F6', fg='#2B2F36'):
    im = Image.new('RGB', (N * cell, N * cell), paper)
    d = ImageDraw.Draw(im)
    for (y, x) in bset:
        d.rectangle([x * cell, y * cell, x * cell + cell - 1, y * cell + cell - 1], fill=fg)
    for i in range(N + 1):
        d.line([0, i * cell, N * cell, i * cell], fill='#D5DBD5')
        d.line([i * cell, 0, i * cell, N * cell], fill='#D5DBD5')
    return im


def sheet(items, path, cell=18, labels=True):
    """items: list of (scene, bset) -> artwork row above board row, one column each."""
    cols = len(items)
    w = N * cell
    im = Image.new('RGB', (cols * (w + 8) + 8, 2 * (w + 8) + 8), '#CFCFCF')
    for k, (sc, bset) in enumerate(items):
        im.paste(art_image(sc, cell), (8 + k * (w + 8), 8))
        im.paste(board_image(bset, cell), (8 + k * (w + 8), 8 + w + 8))
    im.save(path)
    return path
