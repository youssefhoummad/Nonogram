import sys, importlib
sys.path.insert(0, '/workspace/nonogram/tools')
import art15 as A
mod = importlib.import_module(sys.argv[1] if len(sys.argv) > 1 else 'figs.animals')
out = sys.argv[2] if len(sys.argv) > 2 else '/workspace/out/sheet.png'
items = []
for name, cat, level, full, fn in mod.FIGS:
    g = fn()
    cells, colors, digits, pal = A.to_parts(g)
    au = A.audit(cells)
    ok = au['solvable'] and au['unique'] and au['empty_rows'] == 0 and au['empty_cols'] == 0 and A.asymmetric(cells)
    if not au['solvable']:
        fixed, done = A.repair(cells)
        au2 = A.audit(fixed)
        print(f"{name:10s} draw: solvable={au['solvable']} unique={au['unique']} fill={au['fill']} -> repair={done} flips={sum(1 for a,b in zip(cells,fixed) if a!=b)} fill2={au2['fill']}")
        if done:
            # write the repaired pattern back into the drawing: toggled cells become '.' or the nearest colour
            for i, (a, b) in enumerate(zip(cells, fixed)):
                if a != b:
                    y, x = divmod(i, 15)
                    if b: g[y][x] = g[y][x] if g[y][x] != '.' else '1'
                    else: g[y][x] = '.'
    else:
        print(f"{name:10s} draw: solvable={au['solvable']} unique={au['unique']} fill={au['fill']} emptyrows={au['empty_rows']} emptycols={au['empty_cols']} asym={A.asymmetric(cells)}")
    cells2 = A.to_parts(g)[0]
    au3 = A.audit(cells2)
    ok = au3['solvable'] and au3['unique'] and au3['empty_rows'] == 0 and au3['empty_cols'] == 0 and A.asymmetric(cells2)
    items.append((name, g, ok))
    if not ok: print(f"   STILL BAD: {au3}")
A.sheet(items, out, cols=5, cell=96)
print('sheet', out)
for name, g, ok in items:
    print('---', name, 'OK' if ok else 'BAD')
    for r in A.rows(g): print('  ' + r)
