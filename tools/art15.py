"""Authoring + gate for 15x15 coloured nonograms: draw, check (unique solution and
solvable by pure logic), repair a little, and render contact sheets to look at."""
import functools
from PIL import Image, ImageDraw, ImageFont

PAL = {
 '1':('#2B2F36','near-black'), '2':('#8A5A3C','brown'), '3':('#5E3A22','dark brown'),
 '4':('#E8B98A','skin'), '5':('#D9A26E','skin shade'), '6':('#D4453D','red'),
 '7':('#F5C518','yellow'), '8':('#3F7FD6','blue'), '9':('#8CCBF0','sky'),
 'a':('#4FA24A','green'), 'b':('#2F7D45','dark green'), 'c':('#FFFFFF','white'),
 'd':('#9AA3AD','grey'), 'e':('#6E7780','dark grey'), 'f':('#E87AA5','pink'),
 'g':('#8E5BD1','purple'), 'h':('#EE8A36','orange'), 'i':('#2F9C95','teal'),
 'j':('#E8C98A','sand'), 'k':('#F2E8D5','cream'), 'l':('#D9A441','gold'),
 'm':('#5DAE4F','light green'), 'n':('#B7E0F6','light sky'), 'o':('#F2E2B0','light sand'),
 'p':('#CB5A6C','rose'), 'q':('#8ED9CB','light teal'), 'r':('#A8D8F0','pale blue'),
 's':('#C98F5A','tan'), 't':('#3A2A22','deep brown'), 'u':('#B8813F','bronze'),
}
N = 15


def blank():
    return [['.'] * N for _ in range(N)]


def put(g, x, y, ch):
    if 0 <= x < N and 0 <= y < N:
        g[y][x] = ch


def rect(g, x0, y0, x1, y1, ch):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            put(g, x, y, ch)


def ellipse(g, cx, cy, rx, ry, ch):
    for y in range(N):
        for x in range(N):
            if ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1.0:
                put(g, x, y, ch)


def ring(g, cx, cy, rx, ry, ch, w=1.0):
    for y in range(N):
        for x in range(N):
            d = ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2
            if (1 - w / max(rx, ry)) <= d <= 1.0:
                put(g, x, y, ch)


def line(g, x0, y0, x1, y1, ch):
    n = max(abs(x1 - x0), abs(y1 - y0))
    for i in range(n + 1):
        t = i / n if n else 0
        put(g, round(x0 + (x1 - x0) * t), round(y0 + (y1 - y0) * t), ch)


def rows(g):
    return [''.join(r) for r in g]


def from_rows(rs):
    assert len(rs) == N and all(len(r) == N for r in rs), (len(rs), [len(r) for r in rs])
    return [list(r) for r in rs]


# ---------- puzzle maths, the same rules as Engine.kt ----------
def clues(line_):
    out, n = [], 0
    for v in list(line_) + [False]:
        if v:
            n += 1
        elif n:
            out.append(n)
            n = 0
    return out or [0]


@functools.lru_cache(maxsize=None)
def patterns(L, cl):
    if cl == (0,) or not cl:
        return (0,)
    out = []

    def place(i, start, mask):
        if i == len(cl):
            out.append(mask)
            return
        tail = sum(cl[i + 1:]) + len(cl) - i - 1
        run = cl[i]
        for s in range(start, L - run - tail + 1):
            place(i + 1, s + run + 1, mask | (((1 << run) - 1) << s))

    place(0, 0, 0)
    return tuple(out)


def propagate(n, rowp, colp, st):
    changed = True
    while changed:
        changed = False
        for axis in (0, 1):
            for i in range(n):
                idx = (lambda j: i * n + j) if axis == 0 else (lambda j: j * n + i)
                dom = [m for m in (rowp[i] if axis == 0 else colp[i])
                       if all(st[idx(j)] == 0 or st[idx(j)] == (1 if m >> j & 1 else -1) for j in range(n))]
                if not dom:
                    return False
                for j in range(n):
                    bit = 1 << j
                    v = 1 if all(m & bit for m in dom) else (-1 if all(not m & bit for m in dom) else 0)
                    if v and st[idx(j)] == 0:
                        st[idx(j)] = v
                        changed = True
    return True


def grids(cells):
    rowp = [patterns(N, tuple(clues(cells[y * N:(y + 1) * N]))) for y in range(N)]
    colp = [patterns(N, tuple(clues([cells[y * N + x] for y in range(N)]))) for x in range(N)]
    return rowp, colp


def logic_solve(cells):
    rowp, colp = grids(cells)
    st = [0] * (N * N)
    if not propagate(N, rowp, colp, st):
        return None, []
    return [i for i, v in enumerate(st) if v == 0], st


def count_solutions(cells, limit=2):
    rowp, colp = grids(cells)

    def visit(st):
        if not propagate(N, rowp, colp, st):
            return 0
        i = next((k for k, v in enumerate(st) if v == 0), -1)
        if i < 0:
            return 1
        t = 0
        for v in (1, -1):
            c = st[:]
            c[i] = v
            t += visit(c)
            if t >= limit:
                return limit
        return t

    return visit([0] * (N * N))


def solvable(cells):
    und, _ = logic_solve(cells)
    return und is not None and not und


def audit(cells):
    return dict(solvable=solvable(cells), unique=count_solutions(cells) == 1,
                fill=round(sum(cells) / (N * N), 2),
                empty_rows=sum(1 for y in range(N) if not any(cells[y * N:(y + 1) * N])),
                empty_cols=sum(1 for x in range(N) if not any(cells[y * N + x] for y in range(N))))


def asymmetric(cells):
    v = all(cells[y * N + x] == cells[y * N + N - 1 - x] for y in range(N) for x in range(N))
    h = all(cells[y * N + x] == cells[(N - 1 - y) * N + x] for y in range(N) for x in range(N))
    return not (v or h)


def repair(cells, rounds=16):
    """Small nudges around the undecided area until the puzzle is solvable by pure
    logic, keeping the change as small as possible so the drawing still reads."""
    cells = list(cells)
    for _ in range(rounds):
        und, st = logic_solve(cells)
        if und is None:
            return cells, False
        if not und:
            return cells, True
        cand = set()
        for i in und:
            y, x = divmod(i, N)
            for dy in (-1, 0, 1):
                for dx in (-1, 0, 1):
                    if 0 <= y + dy < N and 0 <= x + dx < N:
                        cand.add((y + dy) * N + (x + dx))
        best = None
        for i in sorted(cand):
            t = cells[:]
            t[i] = not t[i]
            u2, _ = logic_solve(t)
            if u2 is not None and len(u2) < len(und):
                score = (len(u2), abs(sum(t) - sum(cells)))
                if best is None or score < best[0]:
                    best = (score, i)
        if best is None:
            break
        cells[best[1]] = not cells[best[1]]
    und, _ = logic_solve(cells)
    return cells, bool(und is not None and not und)


def to_parts(g, bg='#FFFFFF'):
    cells, colors, digits, pal = [], [], [], []
    for y in range(N):
        for x in range(N):
            ch = g[y][x]
            filled = ch != '.'
            cells.append(filled)
            if not filled:
                colors.append(bg)
                digits.append('0')
                continue
            hexv = PAL[ch][0]
            if hexv not in pal:
                pal.append(hexv)
            colors.append(hexv)
            digits.append('0123456789abcdefghijklmnopqrstuvwxyz'[pal.index(hexv)])
    return cells, colors, ''.join(digits), pal


def pack_line(name, category, level, g, full=False, bg='#FFFFFF'):
    cells, colors, digits, pal = to_parts(g, bg)
    bits = ''.join('1' if c else '0' for c in cells)
    return f"{category}|{name}|{N}|{bits}|{','.join(pal)}|{digits}|{level}|{1 if full else 0}", cells


FONT = '/usr/share/fonts/truetype/noto/NotoKufiArabic-Bold.ttf'


def sheet(items, path, cols=5, cell=84, pad=14):
    rowsn = (len(items) + cols - 1) // cols
    im = Image.new('RGB', (cols * (cell + pad) + pad, rowsn * (cell + 34) + pad), 'white')
    d = ImageDraw.Draw(im)
    f = ImageFont.truetype(FONT, 13)
    s = cell / N
    for k, item in enumerate(items):
        name, g, ok = item[0], item[1], item[2]
        full = item[3] if len(item) > 3 else False
        ox = pad + (k % cols) * (cell + pad)
        oy = pad + (k // cols) * (cell + 34)
        for y in range(N):
            for x in range(N):
                ch = g[y][x]
                if ch == '.':
                    col = (140, 203, 240) if full else (255, 255, 255)
                else:
                    col = tuple(int(PAL[ch][0][i:i + 2], 16) for i in (1, 3, 5))
                d.rectangle([ox + x * s, oy + y * s, ox + (x + 1) * s - 1, oy + (y + 1) * s - 1], fill=col)
        d.rectangle([ox, oy, ox + cell, oy + cell],
                    outline=(210, 214, 220) if ok else (220, 40, 40), width=2 if not ok else 1)
        d.text((ox + cell / 2, oy + cell + 6), name, font=f, fill=(30, 34, 40), anchor='ma', direction='rtl')
        if not ok:
            d.text((ox + 3, oy + 3), 'X', font=f, fill=(220, 40, 40))
    im.save(path)
    return path


def tri(g, x0, y0, x1, y1, ch, apex='top'):
    """Filled triangle between two rows; y0 and y1 may be given in either order."""
    if y1 < y0:
        y0, y1 = y1, y0
    w = x1 - x0
    for y in range(y0, y1 + 1):
        t = (y - y0) / max(1, (y1 - y0))
        if apex == 'top':
            half = (w / 2) * t
            cx = (x0 + x1) / 2
            for x in range(round(cx - half), round(cx + half) + 1):
                put(g, x, y, ch)
        else:
            half = (w / 2) * (1 - t)
            cx = (x0 + x1) / 2
            for x in range(round(cx - half), round(cx + half) + 1):
                put(g, x, y, ch)


def outline(g, ch='1'):
    """Dark border just outside the drawn shape, so a pale figure still reads on white."""
    add = []
    for y in range(N):
        for x in range(N):
            if g[y][x] != '.':
                continue
            for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                yy, xx = y + dy, x + dx
                if 0 <= yy < N and 0 <= xx < N and g[yy][xx] != '.':
                    add.append((x, y))
                    break
    for x, y in add:
        g[y][x] = ch
