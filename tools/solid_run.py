"""Fully solid figures (no holes, no stray cells) that still measure in the hard band.

Lever: only the silhouette boundary. Interior cells are never removed, so the figure
stays a solid silhouette; difficulty comes from jagged / irregular edges and thin parts,
which is how the two solid legacy expert pictures (جزرة 16.4, موزة 27.6) get there.
"""
import sys, os, json, time, random, glob
sys.path.insert(0, '/workspace/nonogram/tools')
import grade as G, harden as H

OUT = os.environ.get('SOLID_OUT', '/workspace/out/solidsearch')
N = 15


def comps(cells):
    F = set(cells)
    seen = set(); out = []
    for c in F:
        if c in seen: continue
        st = [c]; seen.add(c); m = []
        while st:
            y, x = st.pop(); m.append((y, x))
            for dy in (-1, 0, 1):
                for dx in (-1, 0, 1):
                    p = (y + dy, x + dx)
                    if p in F and p not in seen:
                        seen.add(p); st.append(p)
        out.append(m)
    return out


def holes(cellset):
    E = {(y, x) for y in range(N) for x in range(N)} - cellset
    out = set(); st = [p for p in E if p[0] in (0, N - 1) or p[1] in (0, N - 1)]
    out.update(st)
    while st:
        y, x = st.pop()
        for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            p = (y + dy, x + dx)
            if p in E and p not in out:
                out.add(p); st.append(p)
    return len(E) - len(out)


def solid_base(grid):
    """Fill interior holes, keep the largest component: the drawn figure as a solid silhouette."""
    cs = {(y, x) for y, r in enumerate(grid) for x, ch in enumerate(r) if ch != '.'}
    E = {(y, x) for y in range(N) for x in range(N)} - cs
    out = set(); st = [p for p in E if p[0] in (0, N - 1) or p[1] in (0, N - 1)]
    out.update(st)
    while st:
        y, x = st.pop()
        for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            p = (y + dy, x + dx)
            if p in E and p not in out:
                out.add(p); st.append(p)
    cs |= (E - out)
    cs = set(max(comps(cs), key=len))
    return cs


def is_solid(cs):
    return holes(cs) == 0 and len(comps(cs)) == 1


def cells_of(cs):
    return [((y, x) in cs) for y in range(N) for x in range(N)]


def boundary_empty(cs):
    out = []
    for (y, x) in cs:
        for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            p = (y + dy, x + dx)
            if 0 <= p[0] < N and 0 <= p[1] < N and p not in cs:
                out.append(p)
    return list(set(out))


def boundary_filled(cs):
    out = []
    for (y, x) in cs:
        for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            p = (y + dy, x + dx)
            if not (0 <= p[0] < N and 0 <= p[1] < N) or p not in cs:
                out.append((y, x)); break
    return out


def mutate(cs, rng, k):
    cur = set(cs)
    for _ in range(k):
        if rng.random() < 0.5:
            be = boundary_empty(cur)
            if be: cur.add(be[rng.randrange(len(be))])
        else:
            bf = boundary_filled(cur)
            if bf: cur.discard(bf[rng.randrange(len(bf))])
    return cur


def grid_of(cs):
    return [''.join('1' if (y, x) in cs else '.' for x in range(N)) for y in range(N)]


def search(name, base, seconds, kmax=None):
    kmax = kmax or int(os.environ.get('SOLID_KMAX', '6'))
    rng = random.Random(sum(ord(c) for c in name) * 977 + 13)
    t0 = time.time(); found = []; probed = 0
    while time.time() - t0 < seconds:
        k = 2 + rng.randrange(kmax - 1)
        cs = mutate(base, rng, k)
        if not is_solid(cs):
            continue
        cells = cells_of(cs)
        if not H.rules_ok(N, cells):
            continue
        g = G.grade(N, cells)
        if g['tech'] not in ('PROBE1', 'PROBE2'):
            continue
        if not (15 <= g['line_pct'] <= 90):
            continue
        probed += 1
        if G.unique(N, cells, node_cap=8000) is not True:
            continue
        found.append(dict(tech=g['tech'], line_pct=g['line_pct'],
                          fill=round(sum(cells) / (N * N), 2), k=k, grid=grid_of(cs)))
        if len(found) >= 3:
            break
    found.sort(key=lambda c: c['k'])
    return found, probed


def main():
    budget = float(sys.argv[1]) if len(sys.argv) > 1 else 90.0
    os.makedirs(OUT, exist_ok=True)
    src = json.load(open('/workspace/out/new15.json'))
    items = [o for o in src if o['ok'] and o['level'] == 3]
    t0 = time.time()
    for o in items:
        path = os.path.join(OUT, o['name'].replace(' ', '_') + '.json')
        if os.path.exists(path):
            continue
        if time.time() - t0 > budget:
            break
        base = solid_base(o['grid'])
        cells = cells_of(base)
        base_g = G.grade(N, cells)
        f, probed = search(o['name'], base, 4.0)
        json.dump(dict(name=o['name'], cat=o['cat'], base=dict(tech=base_g['tech'], line_pct=base_g['line_pct'],
                                                               fill=round(sum(cells) / (N * N), 2)),
                       probed=probed, found=f), open(path, 'w'), ensure_ascii=False)
        print(f"  {o['name']:14s} base {base_g['tech']:7s} {base_g['line_pct']:5.1f} "
              f"-> {len(f)} in-band solid" + (f" best {f[0]['tech']} {f[0]['line_pct']} k={f[0]['k']}" if f else ''))
    print('files', len(glob.glob(OUT + '/*.json')))


if __name__ == '__main__':
    main()
