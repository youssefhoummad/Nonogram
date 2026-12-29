"""Graded difficulty measurement for nonogram pictures of any size.

Three things are measured for each picture, using the same rules the app uses
(one unique solution):
  line_pct  how many cells the plain line solver fills before it stalls
  tech      the shallowest technique that finishes the board:
              LINE    plain line solving is enough
              PROBE1  needs single-cell refutations (assume a cell, propagate, contradiction)
              PROBE2  needs a refutation whose own test needs a refutation
              DEEP    none of the above finishes it
  probes    how many cells had to be forced by a refutation at that level
"""
import functools
import sys


def clues(line_):
    out, n = [], 0
    for v in list(line_) + [False]:
        if v:
            n += 1
        elif n:
            out.append(n)
            n = 0
    return tuple(out) or (0,)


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


class Board:
    """Size-generic propagation over row/column domains."""

    def __init__(self, n, cells):
        self.n = n
        self.cells = cells
        self.rowp = [patterns(n, clues(cells[y * n:(y + 1) * n])) for y in range(n)]
        self.colp = [patterns(n, clues([cells[y * n + x] for y in range(n)])) for x in range(n)]
        self.steps = 0

    def line_dom(self, axis, i, st):
        n = self.n
        ones = zeros = 0
        base = i * n
        for j in range(n):
            v = st[base + j] if axis == 0 else st[j * n + i]
            if v == 1:
                ones |= 1 << j
            elif v == -1:
                zeros |= 1 << j
        pats = self.rowp[i] if axis == 0 else self.colp[i]
        return [m for m in pats if (m & ones) == ones and (m & zeros) == 0]

    def propagate(self, st):
        n = self.n
        changed = True
        while changed:
            changed = False
            for axis in (0, 1):
                for i in range(n):
                    self.steps += 1
                    dom = self.line_dom(axis, i, st)
                    if not dom:
                        return False
                    andm = orm = dom[0]
                    for m in dom[1:]:
                        andm &= m
                        orm |= m
                    for j in range(n):
                        idx = i * n + j if axis == 0 else j * n + i
                        if st[idx] == 0:
                            bit = 1 << j
                            if andm & bit:
                                st[idx] = 1
                                changed = True
                            elif not (orm & bit):
                                st[idx] = -1
                                changed = True
        return True


def completes(b, st, depth, counter, cap=20000):
    """True when st can be completed by propagation plus refutations up to depth."""
    if not b.propagate(st):
        return False
    guard = 0
    while True:
        guard += 1
        if guard > cap:
            return False
        i = next((k for k, v in enumerate(st) if v == 0), -1)
        if i < 0:
            return True
        if depth == 0:
            return False
        forced = 0
        for v in (1, -1):
            t = st[:]
            t[i] = v
            if not completes(b, t, depth - 1, counter, cap):
                forced = -v
                break
        if not forced:
            return False
        st[i] = forced
        counter[0] += 1
        if not b.propagate(st):
            return False


def grade(n, cells):
    b = Board(n, cells)
    st = [0] * (n * n)
    ok = b.propagate(st)
    known = sum(1 for v in st if v)
    line_pct = round(known * 100.0 / (n * n), 1)
    if ok and known == n * n:
        return dict(tech='LINE', probes=0, line_pct=line_pct)
    for depth, name in ((1, 'PROBE1'), (2, 'PROBE2')):
        st = [0] * (n * n)
        counter = [0]
        if completes(b, st, depth, counter):
            return dict(tech=name, probes=counter[0], line_pct=line_pct)
    return dict(tech='DEEP', probes=0, line_pct=line_pct)


def from_line(line):
    f = line.split('|')
    n = int(f[2])
    cells = [c == '1' for c in f[3]]
    return n, cells


def main(path):
    lines = [l for l in open(path, encoding='utf-8').read().splitlines() if l.strip()]
    out = []
    for l in lines:
        f = l.split('|')
        n, cells = from_line(l)
        g = grade(n, cells)
        out.append(dict(name=f[1], size=n, level=int(f[6]), new=l.endswith('|logic'), **g))
    import json
    json.dump(out, open('/workspace/out/grades.json', 'w'), ensure_ascii=False, indent=0)
    from collections import Counter
    print('graded', len(out))
    for lvl in sorted({o['level'] for o in out}):
        sub = [o for o in out if o['level'] == lvl]
        print('level', lvl, len(sub), Counter(o['tech'] for o in sub))
    print('new only:')
    for lvl in (3, 4):
        sub = [o for o in out if o['level'] == lvl and o['new']]
        print(' level', lvl, len(sub), Counter(o['tech'] for o in sub),
              'line_pct min/med/max', min(o['line_pct'] for o in sub),
              sorted(o['line_pct'] for o in sub)[len(sub) // 2], max(o['line_pct'] for o in sub))
    print('legacy level 4:')
    sub = [o for o in out if o['level'] == 4 and not o['new']]
    print(' ', len(sub), Counter(o['tech'] for o in sub))


def unique(n, cells, node_cap=40000):
    """Bounded uniqueness check: True (one solution), False (2+), None (gave up)."""
    b = Board(n, cells)
    nodes = [0]

    def visit(st):
        nodes[0] += 1
        if nodes[0] > node_cap:
            raise RuntimeError('cap')
        if not b.propagate(st):
            return 0
        i = next((k for k, v in enumerate(st) if v == 0), -1)
        if i < 0:
            return 1
        t = 0
        for v in (1, -1):
            c = st[:]
            c[i] = v
            t += visit(c)
            if t >= 2:
                return 2
        return t

    try:
        return visit([0] * (n * n)) == 1
    except RuntimeError:
        return None


def check(path):
    """CI gate: every line that records a band must really measure in that band, with one solution."""
    lines = [l for l in open(path, encoding='utf-8').read().splitlines() if l.strip()]
    fails, checked = [], 0
    for l in lines:
        f = l.split('|')
        if len(f) < 10:
            continue
        n, cells = from_line(l)
        band = f[9]
        checked += 1
        gr = grade(n, cells)
        if gr['tech'] in ('LINE', 'DEEP'):
            fails.append((f[1], 'measured ' + gr['tech']))
            continue
        if (band == 'p2') != (gr['tech'] == 'PROBE2'):
            fails.append((f[1], 'recorded ' + band + ' measured ' + gr['tech']))
        u = unique(n, cells)
        if u is not True:
            fails.append((f[1], 'unique ' + str(u)))
    print(f'difficulty gate: {checked} pictures checked, {len(fails)} failures')
    for x in fails:
        print('  ', x)
    return 1 if fails else 0


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == '--check':
        raise SystemExit(check(sys.argv[2] if len(sys.argv) > 2 else 'app/src/main/assets/packs.txt'))
    main(sys.argv[1] if len(sys.argv) > 1 else '/workspace/nonogram/app/src/main/assets/packs.txt')
