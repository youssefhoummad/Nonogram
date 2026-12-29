"""Collect outline-preserving thinned versions for every صعب picture."""
import sys, os, json, time, glob
sys.path.insert(0, '/workspace/nonogram/tools')
import stuck as S

def main():
    seconds = float(sys.argv[1]) if len(sys.argv) > 1 else 90.0
    src = json.load(open('/workspace/out/new15.json'))
    items = [o for o in src if o['ok'] and o['level'] == 3]
    out_dir = '/workspace/out/preserve'
    os.makedirs(out_dir, exist_ok=True)
    t0 = time.time()
    for o in items:
        path = os.path.join(out_dir, o['name'].replace(' ', '_') + '.json')
        if os.path.exists(path):
            continue
        if time.time() - t0 > seconds:
            break
        found = S.search_preserve(o['name'], o['grid'], 6.0)
        json.dump(dict(name=o['name'], cat=o['cat'], found=found), open(path, 'w'), ensure_ascii=False)
        print(f"  {o['name']:14s} {len(found)}" + (f" best {found[0]['tech']} {found[0]['line_pct']} cov {found[0]['cov']}" if found else ''))
    print('done so far', len(glob.glob(out_dir + '/*.json')))

main()
