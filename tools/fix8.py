"""Targeted search for the figures that still read poorly."""
import sys, json, time
sys.path.insert(0, '/workspace/nonogram/tools')
import outline_run as O

TARGETS = ['سطل', 'مقص', 'هاتف', 'كرسي', 'ديك', 'كأس شاي', 'سلة', 'ثعلب']


def main():
    budget = float(sys.argv[1]) if len(sys.argv) > 1 else 100.0
    src = json.load(open('/workspace/out/new15.json'))
    base = {o['name']: o['grid'] for o in src if o['ok'] and o['level'] == 3}
    cat = {o['name']: o['cat'] for o in src if o['ok'] and o['level'] == 3}
    out = {}
    t0 = time.time()
    for nm in TARGETS:
        if time.time() - t0 > budget:
            break
        g0 = base[nm]
        best = []
        t1 = time.time()
        while time.time() - t1 < max(6.0, budget / len(TARGETS)):
            for c in O.search(nm, g0, 3.0):
                if c['big'] >= 0.95 and c['cov'] >= 0.75:
                    best.append(c)
            if len(best) >= 2:
                break
        if best:
            best.sort(key=lambda c: -c['cov'])
            out[nm] = best[0]
            print(f"  {nm:10s} found {len(best)} best {best[0]['tech']} {best[0]['line_pct']} cov {best[0]['cov']} big {best[0]['big']}")
        else:
            print(f"  {nm:10s} nothing nameable inside the band")
    json.dump([dict(name=k, cat=cat[k], **v) for k, v in out.items()],
              open('/workspace/out/fix8.json', 'w'), ensure_ascii=False)


main()
