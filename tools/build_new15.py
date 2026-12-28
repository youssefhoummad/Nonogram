"""Build the new 15x15 pictures: draw, nudge to logic-solvability, check every rule
the app enforces, and report what passed. Nothing is written to packs.txt here."""
import sys, importlib, json
sys.path.insert(0, '/workspace/nonogram/tools')
import art15 as A

MODULES = ['figs.animals', 'figs.animals2', 'figs.animals3', 'figs.mixed1',
           'figs.things1', 'figs.things2', 'figs.people2', 'figs.scenes2',
           'figs.scenes3', 'figs.scenes4', 'figs.scenes5', 'figs.scenes6', 'figs.scenes7']


def evaluate(fn, full):
    g = fn()
    cells = A.to_parts(g)[0]
    flips = 0
    if not A.solvable(cells):
        fixed, done = A.repair(cells)
        if not done:
            return None, 'not solvable even after nudges'
        flips = sum(1 for a, b in zip(cells, fixed) if a != b)
        for i, (a, b) in enumerate(zip(cells, fixed)):
            if a != b:
                y, x = divmod(i, A.N)
                g[y][x] = g[y][x] if (b and g[y][x] != '.') else ('1' if b else '.')
        cells = A.to_parts(g)[0]
    au = A.audit(cells)
    pct = sum(cells) * 100 // (A.N * A.N)
    problems = []
    if not au['solvable']: problems.append('needs guessing')
    if not au['unique']: problems.append('more than one solution')
    if au['empty_rows'] or au['empty_cols']: problems.append('empty line')
    if not A.asymmetric(cells): problems.append('symmetric')
    if not (30 <= pct <= 66): problems.append(f'fill {pct}%')
    return (g, cells, flips, pct, problems), None


def main():
    out = []
    for m in MODULES:
        mod = importlib.import_module(m)
        for name, cat, level, full, fn in mod.FIGS:
            res, err = evaluate(fn, full)
            if err:
                out.append(dict(name=name, module=m, level=level, ok=False, why=err))
                continue
            g, cells, flips, pct, problems = res
            out.append(dict(name=name, cat=cat, module=m, level=level, ok=not problems, flips=flips,
                            pct=pct, why=', '.join(problems) or 'ok', grid=A.rows(g)))
    ok = [o for o in out if o['ok']]
    print(json.dumps(dict(total=len(out), ok=len(ok),
                          by_level={str(l): sum(1 for o in ok if o['level'] == l) for l in (3, 4)},
                          failed=[(o['name'], o['why']) for o in out if not o['ok']],
                          nudged=[(o['name'], o['flips']) for o in ok if o['flips']]),
                     ensure_ascii=False, indent=1))
    json.dump(out, open('/workspace/out/new15.json', 'w'), ensure_ascii=False)


main()
