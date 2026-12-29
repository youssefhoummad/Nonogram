"""Swap the hardened 15x15 صعب grids into packs.txt, recording the measured band."""
import sys, json
sys.path.insert(0, '/workspace/nonogram/tools')
import art15 as A

B36 = '0123456789abcdefghijklmnopqrstuvwxyz'
PACKS = '/workspace/nonogram/app/src/main/assets/packs.txt'


def line(cat, name, grid, band):
    pal, bits, digits = [], [], []
    for y in range(15):
        for x in range(15):
            ch = grid[y][x]
            if ch == '.':
                bits.append('0')
                digits.append('0')
                continue
            bits.append('1')
            h = A.PAL[ch][0]
            if h not in pal:
                pal.append(h)
            digits.append(B36[pal.index(h)])
    return f"{cat}|{name}|15|{''.join(bits)}|{','.join(pal)}|{''.join(digits)}|3|0|logic|{band}"


def main():
    ready = {o['name']: o for o in json.load(open('/workspace/out/specks_ready.json'))}
    lines = [l for l in open(PACKS, encoding='utf-8').read().splitlines() if l.strip()]
    out, swapped = [], 0
    for l in lines:
        f = l.split('|')
        if len(f) > 8 and f[8] == 'logic' and f[6] == '3':
            key = f[1][:-2].strip() if f[1].endswith('٢') else f[1]
            o = ready.get(key)
            assert o, f'no hardened grid for {f[1]}'
            band = 'p2' if o['tech'] == 'PROBE2' else 'p1'
            out.append(line(f[0], f[1], o['grid'], band))
            swapped += 1
        else:
            out.append(l)
    open(PACKS, 'w', encoding='utf-8').write('\n'.join(out) + '\n')
    print('swapped', swapped, 'lines; file now', len(out))


main()
