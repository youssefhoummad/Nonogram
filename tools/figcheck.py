"""Check ASCII-drawn figures: fill, app rules, difficulty band, unique solution."""
import sys
sys.path.insert(0, '/workspace/nonogram/tools')
import art15 as A, grade as G, harden as H

def grid_from(rows):
    rows = [(r[:15] + '.' * 15)[:15] for r in rows]
    assert len(rows) == 15, len(rows)
    return [list(r) for r in rows]

def check(name, rows, verbose=True):
    g = grid_from(rows); n = 15
    c = H.to_cells(n, g)
    rules = H.rules_ok(n, c)
    gr = G.grade(n, c)
    u = G.unique(n, c) if rules else None
    er = [y for y in range(n) if not any(c[y*n:(y+1)*n])]
    ec = [x for x in range(n) if not any(c[y*n+x] for y in range(n))]
    if verbose:
        print(f'{name:12s} fill {round(sum(c)/(n*n),2)} {gr["tech"]:7s} line {gr["line_pct"]:5.1f} '
              f'rules {rules} unique {u} emptyrows {er} emptycols {ec}')
    return dict(name=name, grid=[''.join(r) for r in g], tech=gr['tech'], line=gr['line_pct'], rules=rules, unique=u)
