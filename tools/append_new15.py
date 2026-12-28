"""Append the gated 15x15 pictures from /workspace/out/new15.json to packs.txt."""
import json, sys
sys.path.insert(0, '/workspace/nonogram/tools')
import art15 as A

B36 = '0123456789abcdefghijklmnopqrstuvwxyz'
SKY = '#8CCBF0'
PACKS = '/workspace/nonogram/app/src/main/assets/packs.txt'


def line(name, cat, level, grid_rows, full):
    pal = [SKY] if full else []
    bits, digits = [], []
    for y in range(A.N):
        for x in range(A.N):
            ch = grid_rows[y][x]
            if ch == '.':
                bits.append('0')
                digits.append('0')
                continue
            bits.append('1')
            h = A.PAL[ch][0]
            if h not in pal:
                pal.append(h)
            digits.append(B36[pal.index(h)])
    if not pal:
        pal = ['#2B2F36']
    return f"{cat}|{name}|{A.N}|{''.join(bits)}|{','.join(pal)}|{''.join(digits)}|{level}|{1 if full else 0}"


def main():
    d = json.load(open('/workspace/out/new15.json'))
    ok = [o for o in d if o['ok']]
    ok.sort(key=lambda o: (o['level'], o['module'], o['name']))
    old = open(PACKS, encoding='utf-8').read()
    have = {'|'.join(l.split('|')[:3]) for l in old.splitlines() if l.strip()}
    out, n3, n4 = [], 0, 0
    for o in ok:
        l = line(o['name'], o['cat'], o['level'], o['grid'], o['level'] == 4)
        f = l.split('|')
        if '|'.join(f[:3]) in have:
            l = line(o['name'] + ' ٢', o['cat'], o['level'], o['grid'], o['level'] == 4)
            f = l.split('|')
            print('renamed', o['name'], '->', f[1])
        out.append(l)
        n3 += o['level'] == 3
        n4 += o['level'] == 4
    if old and not old.endswith('\n'):
        old += '\n'
    open(PACKS, 'w', encoding='utf-8').write(old + '\n'.join(out) + '\n')
    print(f'appended {len(out)} lines (level3={n3}, level4={n4})')


main()
