# -*- coding: utf-8 -*-
"""The 45 remaining صعب pictures as detailed scenes, legacy expert style."""
import sys
sys.path.insert(0, '/workspace/nonogram/tools')
import scene as SC

S15 = 's' * 15

SC.TEMPLATES.update({
    'field': [
        S15,
        's' + 'ccc' + 's' * 6 + 'uuu' + 'ss',
        's' + 'ccc' + 's' * 6 + 'uuu' + 'ss',
        S15,
        'ss' + 'cc' + 's' * 11,
        S15, S15, S15, S15, S15, S15, S15,
        'g' * 15, 'g' * 15, 'g' * 15,
    ],
    'savanna': [
        S15,
        'suu' + 's' * 12,
        'suu' + 's' * 12,
        S15, S15, S15, S15, S15, S15, S15,
        'b' * 15, 'b' * 15, 'b' * 15, 'b' * 15, 'b' * 15,
    ],
    'sea': [
        S15,
        's' * 11 + 'uuu' + 's',
        's' * 11 + 'uuu' + 's',
        S15, S15, S15, S15,
        'w' * 15, 'w' * 15, 'w' * 15, 'w' * 15, 'w' * 15, 'w' * 15, 'w' * 15, 'w' * 15,
    ],
    'room': [
        S15,
        'wfffffff' + 'w' * 7,
        'wfsssssf' + 'w' * 7,
        'wfsyyssf' + 'w' * 7,
        'wfsssssf' + 'w' * 7,
        'wfffffff' + 'w' * 7,
        S15, S15, S15, S15, S15, S15, S15,
        'd' * 15, 'd' * 15,
    ],
    'table': [
        'w' * 15, 'w' * 15, 'w' * 15, 'w' * 15, 'w' * 15,
        'w' * 15, 'w' * 15, 'w' * 15, 'w' * 15, 'w' * 15,
        't' * 15, 't' * 15, 't' * 15, 't' * 15, 't' * 15,
    ],
})

BASE = {
    'field': dict(s='#8CCBF0', S='#A8DCF5', u='#F5C518', g='#3F9B58', d='#B8C93A', c='#FFFFFF',
                  texture=[('s', 'S', 26, 5), ('g', 'd', 26, 9)]),
    'savanna': dict(s='#F2C98A', S='#E8B96A', u='#F5E9A0', b='#C9A55A', B='#B8954A',
                    texture=[('s', 'S', 24, 11), ('b', 'B', 28, 13)]),
    'sea': dict(s='#8CCBF0', S='#A8DCF5', u='#F5C518', w='#2F7D8C', W='#4FA0AE',
                texture=[('s', 'S', 26, 17), ('w', 'W', 26, 19)]),
    'room': dict(w='#EFE3CC', v='#E4D6BC', f='#FFFFFF', s='#8CCBF0', y='#F5C518', d='#8A5A3C',
                 n='#7A4B2E', texture=[('w', 'v', 30, 23), ('d', 'n', 28, 29), ('s', 'c', 22, 31)],
                 c='#FFFFFF', g='#3F9B58', l='#2F6B4A', t='#6B4A2F', m='#E87AA5'),
    'table': dict(w='#EFE3CC', v='#E4D6BC', t='#8A5A3C', n='#7A4B2E',
                  texture=[('w', 'v', 30, 37), ('t', 'n', 28, 41)], g='#3F9B58', l='#2F6B4A'),
}

SCENES = []

PROP = {
    'tree': """
.lllll.
lllllll
.lllll.
...t...
...t...
""",
    'bush': """
.ggg.
ggggg
""",
    'fence': """
ttttttt
.t...t.
""",
    'flowers': """
.m..m.
......
""",
    'bird': "n",
}


def add(name, cat, bg, pal, ink, patches, tex_extra=()):
    p = dict(BASE[bg])
    p.update(pal)
    tex = list(p.pop('texture'))
    tex += list(tex_extra)
    SCENES.append(dict(name=name, cat=cat, bg=bg, palette=p, texture=tex, ink=set(ink),
                       patches=patches))


# ---------------- batch 1: field animals ----------------
add('أرنب', 'حيوان', 'field',
    dict(k='#C9B7A0', t='#F4F4F0', p='#2B2F36', n='#E87AA5'),
    'ktnp',
    [(2, 3, """
.k.......k.
.k.......k.
.kk.....kk.
.kkkkkkkkk.
kkpkkkkkpkk
kkkkknkkkkk
.kkkkkkkkk.
kktttttttkk
.kk.....kk.
""")])

add('حصان', 'حيوان', 'field',
    dict(k='#8A5A3C', m='#5A3D26', t='#2B2F36'),
    'kmt',
    [(1, 3, """
.........kk..
........kkkk.
.......kkkkkk
kkkkkkkkkkkk.
kkkkkkkkkkkk.
kkkkkkkkkkkk.
.kkkkkkkkkk..
.k.k....k.k..
.t.t....t.t..
""")])

add('ثور', 'حيوان', 'field',
    dict(k='#5E3A22', m='#3E2412', t='#F4F4F0', n='#E8A93A', p='#2B2F36'),
    'kmtnp',
    [(1, 3, """
t...........t
.tt.......tt.
..kkkkkkkkk..
.kkkkkkkkkkk.
kkkpkkkkkpkkk
kkkkknnnkkkkk
.kkkkkkkkkkk.
.k.k.....k.k.
.t.t.....t.t.
""")])

add('خروف', 'حيوان', 'field',
    dict(k='#F4F4F0', m='#D9D9D0', t='#2B2F36', n='#E8A93A'),
    'kmnt',
    [(1, 3, """
..kkkkkkkkk..
.kkkkkkkkkkk.
kkkkkkkkkkkkk
kkkkkkkkkkkkk
kkkmkkkkkmkkk
kkkkknnnkkkkk
.kkkkkkkkkkk.
.k.k.....k.k.
.t.t.....t.t.
""")])

add('حمار', 'حيوان', 'field',
    dict(k='#8A8F98', m='#6E737C', t='#2B2F36', n='#F4F4F0'),
    'kmnt',
    [(1, 3, """
..........kk.
.........kkkk
........kkkkk
kkkkkkkkkkkk.
kkkkkkkkkkkk.
kkkkkkkkkkkk.
.kkkkkkkkkk..
.k.k....k.k..
.t.t....t.t..
""")])

add('ديك', 'حيوان', 'field',
    dict(k='#C0392B', m='#E8A93A', t='#2B2F36', n='#F5C518', q='#3F9B58', y='#2B2F36'),
    'kmntq',
    [(1, 3, """
...nnn.......
..kkkkk......
.kkykkkk.....
.kkkkkkkmm...
..kkkkkkmmm..
..kkkkkkmmm..
...kkkkkk....
...t...t.....
..t.....t....
""")])

add('ضفدع', 'حيوان', 'field',
    dict(k='#3F9B58', m='#2F6B4A', t='#2B2F36', n='#F4F4F0', y='#F4F4F0', q='#2F6B4A'),
    'kmntqy',
    [(1, 3, """
..kk.....kk..
..ky.....yk..
.kkkkkkkkkkk.
kkkkkkkkkkkkk
kkkkkkkkkkkkk
.kttttttttk..
.k.k.....k.k.
qqqqqqqqqqqqq
qqqqqqqqqqqqq
""")])

add('قنفذ', 'حيوان', 'field',
    dict(k='#6B4A2F', m='#8A5A3C', t='#2B2F36', n='#E8B98A'),
    'kmnt',
    [(1, 3, """
..k.k.k.k.k..
.kkkkkkkkkkk.
kkkkkkkkkkkkk
kkkkkkkkknnkk
kkkkkkkkknnkk
.kkkkkkkkkkk.
..k.k.k.k.k..
.t.t.....t.t.
""")])

# ---------------- batch 2: field/savanna animals ----------------
add('نمر', 'حيوان', 'savanna',
    dict(k='#E8A93A', m='#2B2F36', t='#F4F4F0', n='#2B2F36', p='#2B2F36', l='#3F9B58', g='#3F9B58'),
    'kmtnplg',
    [(0, 6, PROP['tree']), (10, 4, PROP['bird']),
     (1, 3, """
.........kk..
........kkkk.
.......kkkkkk
kkkkkkkkkkkk.
kmkmkmkmkmkm.
kkkkkkkkkkkk.
.kkkkkkkkkk..
.k.k....k.k..
.t.t....t.t..
""")])

add('أسد', 'حيوان', 'savanna',
    dict(k='#E8A93A', m='#B8722F', t='#F4F4F0', n='#8A5A3C', p='#2B2F36', l='#3F9B58', g='#3F9B58'),
    'kmtnp',
    [(8, 5, PROP['tree']), (2, 2, PROP['bird']),
     (1, 3, """
.mmmmmmmmmm..
mmmmmmmmmmm..
mmkkkkkkkmm..
mkkkkkkkkkm..
kkkpkkkpkkk..
kkkkknnkkkk..
mkkkkkkkkkm..
.mkkkkkkkm...
..k.k..k.k...
""")])

add('دب', 'حيوان', 'field',
    dict(k='#6B4A2F', m='#8A5A3C', t='#2B2F36', n='#E8B98A', p='#2B2F36', l='#2F6B4A'),
    'kmntp',
    [(0, 5, PROP['bush']),
     (1, 2, """
..kk.....kk..
.kkkk...kkkk.
.kkkkkkkkkkk.
kkkkkkkkkkkkk
kkkpkkkkkpkkk
kkkkknnnkkkkk
kkkkkkkkkkkkk
.kkkkkkkkkkk.
.k.k.....k.k.
""")])

add('ثعلب ٢', 'حيوان', 'field',
    dict(k='#EE8A36', m='#C0392B', t='#2B2F36', n='#F4F4F0', p='#2B2F36', l='#2F6B4A', q='#8A5A3C'),
    'kmntp',
    [(0, 6, PROP['tree']), (12, 3, PROP['bird']),
     (1, 3, """
.........kk..
........kkkk.
.......kkkkkk
kkkkkkkkkkkk.
kkkkkkkkkkkk.
kkkkkkkkkkkk.
.kkkkkkkkkk..
.k.k....k.k..
.t.t....t.t..
""")])

add('كلب', 'حيوان', 'field',
    dict(k='#B8722F', m='#8A5A3C', t='#2B2F36', n='#F4F4F0', p='#2B2F36', l='#2F6B4A', q='#8A5A3C'),
    'kmntp',
    [(8, 8, PROP['fence']), (0, 4, PROP['bush']),
     (1, 3, """
.........kk..
........kkkk.
.......kkkkkk
kkkkkkkkkkkk.
kkkkkkkkkkkk.
kkkkkkkkkkkk.
.kkkkkkkkkk..
.k.k....k.k..
.t.t....t.t..
""")])

add('غزال', 'حيوان', 'field',
    dict(k='#C9A55A', m='#8A5A3C', t='#2B2F36', n='#F4F4F0', p='#2B2F36', l='#2F6B4A'),
    'kmntp',
    [(0, 4, PROP['tree']), (1, 2, """
.....k...k...
.....k...k...
......k.k....
.......k.....
kkkkkkkkkkk..
kkkkkkkkkkkk.
.kkkkkkkkkk..
.k.k....k.k..
.t.t....t.t..
""")])

add('قرد', 'حيوان', 'field',
    dict(k='#6B4A2F', m='#8A5A3C', t='#2B2F36', n='#E8B98A', p='#2B2F36', l='#2F6B4A', q='#8A5A3C'),
    'kmntp',
    [(1, 4, PROP['tree']), (12, 8, PROP['flowers']),
     (4, 2, """
..kkkkk..
.kkkkkkk.
kkpkkkpkk
kkkknkkkk
kkkkkkkkk
.kkkkkkk.
kk.kkk.kk
k..kkk..k
""")])

add('قرد صغير', 'حيوان', 'field',
    dict(k='#8A5A3C', m='#B8722F', t='#2B2F36', n='#E8B98A', p='#2B2F36', l='#2F6B4A'),
    'kmntp',
    [(8, 4, PROP['tree']), (1, 9, PROP['flowers']),
     (4, 4, """
..kkkkk..
.kkkkkkk.
kkpkkkpkk
kkkknkkkk
.kkkkkkk.
kk.kkk.kk
""")])

# ---------------- batch 3: savanna / sea ----------------
add('زرافة ٢', 'حيوان', 'savanna',
    dict(k='#E8C98A', m='#8A5A3C', t='#2B2F36', n='#2B2F36', p='#2B2F36', l='#3F9B58'),
    'kmntp',
    [(10, 4, PROP['tree']),
     (2, 2, """
..kkk......
.kkkkk.....
..kkk......
...kk......
...kk......
..kkkk.....
.kkkkkkkk..
kkkkkkkkkkk
.k.k...k.k.
""")])

add('جمل ٢', 'حيوان', 'savanna',
    dict(k='#C9A55A', m='#8A5A3C', t='#2B2F36', n='#2B2F36', p='#2B2F36', l='#3F9B58'),
    'kmntp',
    [(11, 5, PROP['tree']),
     (1, 3, """
.....kk....
....kkkk...
..kkkkkkk..
.kkkkkkkkk.
kkkkkkkkkkk
kkkkkkkkkkk
.kkkkkkkkk.
.k.k...k.k.
.t.t...t.t.
""")])

add('خنزير', 'حيوان', 'field',
    dict(k='#E87AA5', m='#C0392B', t='#2B2F36', n='#C0392B', p='#2B2F36', l='#2F6B4A'),
    'kmntp',
    [(0, 6, PROP['bush']), (12, 8, PROP['flowers']),
     (1, 3, """
..kk....kk.
.kkkkkkkkk.
kkkkkkkkkkk
kkpkkkkkpkk
kkkknnnkkkk
kkkkkkkkkkk
.kkkkkkkkk.
.k.k...k.k.
""")])

add('فأر', 'حيوان', 'field',
    dict(k='#8A8F98', m='#6E737C', t='#2B2F36', n='#E87AA5', p='#2B2F36', l='#2F6B4A'),
    'kmntp',
    [(12, 4, PROP['flowers']), (0, 8, PROP['bush']),
     (3, 4, """
..kk...kk..
.kkkk.kkkk.
..kkkkkkk..
.kkpkkkpkk.
.kkkknkkkk.
..kkkkkkk..
...kkkkk...
...........
""")])

add('سلحفاة ٢', 'حيوان', 'field',
    dict(k='#3F9B58', m='#8A5A3C', t='#2B2F36', n='#2B2F36', p='#2B2F36', l='#2F6B4A'),
    'kmntp',
    [(0, 5, PROP['bush']), (12, 9, PROP['flowers']),
     (1, 4, """
..kkkkkkk..
.kmmmmmmmk.
kmmmmmmmmmk
kmmkmmmmkmm
kmmmmmmmmmk
.kmmmmmmmk.
..kkkkkkk..
.t.k...k.t.
""")])

add('بطة', 'حيوان', 'sea',
    dict(k='#F4F4F0', m='#E8A93A', t='#2B2F36', n='#E8A93A', p='#2B2F36', y='#2B2F36', l='#2F6B4A'),
    'kmntpy',
    [(1, 3, """
.....kkk...
....kkkkk..
....kkykk..
....kkkknn.
..kkkkkkk..
.kkkkkkkkk.
kkkkkkkkkkk
""")])

add('بطريق', 'حيوان', 'sea',
    dict(k='#2B2F36', t='#F4F4F0', n='#E8A93A', p='#F4F4F0', y='#F4F4F0', m='#3B4A7A'),
    'ktnpym',
    [(3, 2, """
...kkkkk...
..kkkkkkk..
..kkykykk..
..kkknkkk..
.kktttttkk.
.kktttttkk.
.kktttttkk.
..kkkkkkk..
..nn...nn..
""")])

add('سمكة ٢', 'حيوان', 'sea',
    dict(k='#E8A93A', m='#C0392B', t='#2B2F36', n='#F4F4F0', p='#2B2F36', y='#2B2F36', q='#C0392B'),
    'kmntpy',
    [(1, 4, """
...kkkk....
..kkkkkkk..
.kkpkkkkkk.
kkkkkkkkkkq
.kkkkkkkkkq
..kkkkkkk..
...kkkk....
""")])

# ---------------- batch 4: people ----------------
add('امرأة', 'أنشطة', 'room',
    dict(k='#E8B98A', m='#2B2F36', t='#2B2F36', n='#E87AA5', p='#2B2F36', q='#C0392B', l='#2F6B4A'),
    'kmtnpq',
    [(9, 8, PROP['flowers']),
     (3, 2, """
..mmmmm....
.mmmmmmm...
.mkkkkkm...
.mkpkkkm...
.mkkkkkm...
..kkkkk....
.qqqqqqq...
qqqqqqqqq..
qqqqqqqqqq.
""")])

add('رجل', 'أنشطة', 'room',
    dict(k='#E8B98A', m='#2B2F36', t='#2B2F36', n='#E87AA5', p='#2B2F36', q='#3F6BB5', l='#2F6B4A'),
    'kmtnpq',
    [(0, 8, PROP['bush']),
     (3, 2, """
..mmmmm....
.mmmmmmm...
.mkkkkkm...
.mkpkkkm...
..kkkkk....
.qqqqqqq...
qqqqqqqqq..
.kk...kk...
.tt...tt...
""")])

add('طفل', 'أنشطة', 'room',
    dict(k='#E8B98A', m='#8A5A3C', t='#2B2F36', n='#E87AA5', p='#2B2F36', q='#3F9B58', l='#2F6B4A'),
    'kmtnpq',
    [(10, 9, PROP['flowers']),
     (4, 4, """
..mmm......
.mmmmm.....
.mkkkm.....
.mkpkm.....
..kkk......
.qqqqq.....
qqqqqqq....
.k...k.....
.t...t.....
""")])

add('فلاح', 'أنشطة', 'field',
    dict(k='#C98A55', m='#5E3A22', t='#2B2F36', n='#E87AA5', p='#2B2F36', q='#3F6BB5', h='#E8C98A', l='#2F6B4A'),
    'kmtnpqh',
    [(11, 5, PROP['bush']), (0, 9, PROP['flowers']),
     (3, 2, """
..hhhhh....
.hhhhhhh...
..kkkkk....
..kpkkk....
.qqqqqqq...
qqqqqqqqq..
.qqqqqqq...
.kk...kk...
.tt...tt...
""")])

add('طباخ', 'أنشطة', 'room',
    dict(k='#E8B98A', m='#2B2F36', t='#2B2F36', n='#E87AA5', p='#2B2F36', f='#FFFFFF', q='#3F6BB5', l='#2F6B4A'),
    'kmtnpqf',
    [(0, 7, PROP['bush']),
     (3, 2, """
..fffff....
.fffffff...
..kkkkk....
..kpkkk....
.fffffff...
fffffffff..
.fffffff...
.kk...kk...
.tt...tt...
""")])

add('رسام', 'أنشطة', 'room',
    dict(k='#E8B98A', m='#5E3A22', t='#2B2F36', n='#E87AA5', p='#2B2F36', q='#3F6BB5', f='#FFFFFF', y='#F5C518', l='#2F6B4A'),
    'kmtnpqfy',
    [(10, 3, """
.ffff.
ffffff
.ffff.
..tt..
..tt..
"""),
     (2, 2, """
..mmmm.....
.mmmmmm....
.mkkkm.....
.mkpkm.....
..kkk......
.qqqqq.....
qqqqqqq....
.k...k.....
.t...t.....
""")])

add('طبيب', 'أنشطة', 'room',
    dict(k='#E8B98A', m='#2B2F36', t='#2B2F36', n='#E87AA5', p='#2B2F36', q='#3F6BB5', f='#FFFFFF', l='#2F6B4A'),
    'kmtnpqf',
    [(0, 6, PROP['bush']),
     (3, 2, """
..mmmmm....
.mmmmmmm...
.mkkkkkm...
.mkpkkkm...
..kkkkk....
.fffffff...
fffffffff..
.fffffff...
.kk...kk...
""")])

add('معلم', 'أنشطة', 'room',
    dict(k='#E8B98A', m='#5E3A22', t='#2B2F36', n='#E87AA5', p='#2B2F36', q='#3F6BB5', f='#F2E8D5', l='#2F6B4A'),
    'kmtnpqf',
    [(0, 9, PROP['bush']),
     (3, 2, """
..mmmmm....
.mmmmmmm...
.mkkkkkm...
.mkpkkkm...
..kkkkk....
.qqqqqqq...
qqqqqqqqq..
.kk...kk...
.tt...tt...
""")])

add('لاعب كرة', 'أنشطة', 'field',
    dict(k='#C98A55', m='#2B2F36', t='#2B2F36', n='#F4F4F0', p='#2B2F36', q='#C0392B', f='#FFFFFF', l='#2F6B4A'),
    'kmtnpqf',
    [(0, 5, PROP['bush']), (11, 8, PROP['flowers']),
     (3, 2, """
..mmmmm....
.mmmmmmm...
.mkkkkkm...
.mkpkkkm...
..kkkkk....
.qqqqqqq...
qqqqqqqqq..
.kk...kk...
..nn.nn....
""")])

add('مسافر', 'أنشطة', 'room',
    dict(k='#C98A55', m='#2B2F36', t='#2B2F36', n='#8A5A3C', p='#2B2F36', q='#3F9B58', l='#2F6B4A'),
    'kmtnpq',
    [(0, 7, PROP['bush']),
     (3, 2, """
..mmmmm....
.mmmmmmm...
.mkkkkkm...
.mkpkkkm...
..kkkkk....
.qqqqqqq...
qqqqqqqqq..
.kk...kk...
.nnnnnnn...
""")])

# ---------------- batch 5: things on a table ----------------
add('مقص', 'أشياء', 'table',
    dict(k='#B8C0C8', m='#C0392B', t='#6B4A2F', n='#E8A93A', p='#2B2F36'),
    'kmnp',
    [(3, 3, """
..kk...kk..
...kk.kk...
....kkk....
...kk.kk...
..kk...kk..
..mm...mm..
.mmmm.mmmm.
..mm...mm..
""")])

add('جرة', 'أشياء', 'table',
    dict(k='#3F9B58', m='#2F6B4A', n='#E8A93A', p='#2B2F36', q='#F4F4F0'),
    'kmnpq',
    [(3, 2, """
...kkkkk...
..kkkkkkk..
...kkkkk...
..kkkkkkk..
.kkkkkkkkk.
.kkkqqqkkk.
.kkkkkkkkk.
..kkkkkkk..
""")])

add('حذاء ٢', 'أشياء', 'table',
    dict(k='#5E3A22', m='#2B2F36', n='#E8A93A', p='#2B2F36'),
    'kmnp',
    [(2, 4, """
..kkkk.....
.kkkkkk....
.kkkkkkkkk.
kkkkkkkkkkk
mmmmmmmmmm.
""")])

add('سلة', 'أشياء', 'table',
    dict(k='#8A5A3C', m='#C9A55A', n='#E8A93A', p='#2B2F36'),
    'kmnp',
    [(2, 2, """
...kkkkk...
..k.....k..
.kkkkkkkkk.
kmkmkmkmkmk
kmmmmmmmmmk
kmkmkmkmkmk
.kkkkkkkkk.
""")])

add('قبعة', 'أشياء', 'table',
    dict(k='#2B2F36', m='#C0392B', n='#E8A93A', p='#2B2F36'),
    'kmnp',
    [(2, 4, """
...kkkkk...
...kkkkk...
...kkkkk...
kkkkkkkkkkk
mmmmmmmmmmm
""")])

add('كاميرا', 'أشياء', 'table',
    dict(k='#2B2F36', m='#8A8F98', n='#E8A93A', p='#5FBCCB', q='#F4F4F0'),
    'kmnpq',
    [(2, 3, """
..kkkkkkkkk
.kkkkkkkkkk
kkkkkkkkkkk
kkkppppkkkk
kkkppppkkkk
kkkkkkkkkkk
.kkkkkkkkkk
""")])

add('كتاب', 'أشياء', 'table',
    dict(k='#C0392B', m='#F2E8D5', n='#E8A93A', p='#2B2F36'),
    'kmnp',
    [(2, 3, """
...kkkkkk..
..kmmmmmmk.
..kmmmmmmk.
..kmmmmmmk.
..kmmmmmmk.
..kmmmmmmk.
...kkkkkk..
""")])

add('كرسي', 'أشياء', 'table',
    dict(k='#8A5A3C', m='#5E3A22', n='#E8A93A', p='#2B2F36'),
    'kmnp',
    [(2, 3, """
kkkk.......
kkkk.......
kkkk.......
kkkkkkkkkkk
kkkkkkkkkkk
kk.......kk
kk.......kk
""")])

add('هاتف', 'أشياء', 'table',
    dict(k='#2B2F36', m='#5FBCCB', n='#E8A93A', p='#2B2F36'),
    'kmnp',
    [(3, 2, """
..kkkkkkk..
..kmmmmmk..
..kmmmmmk..
..kmmmmmk..
..kkkkkkk..
....kkk....
""")])

add('صندوق', 'أشياء', 'table',
    dict(k='#8A5A3C', m='#C9A55A', n='#E8A93A', p='#2B2F36'),
    'kmnp',
    [(1, 3, """
kkkkkkkkkkk
kmmmmmmmmmk
kmkmkmkmkmk
kmmmmmmmmmk
kmkmkmkmkmk
kkkkkkkkkkk
""")])

add('سطل', 'أشياء', 'table',
    dict(k='#8A8F98', m='#5FBCCB', n='#E8A93A', p='#2B2F36'),
    'kmnp',
    [(3, 2, """
..k.....k..
.kkkkkkkkk.
.kmmmmmmmk.
.kmmmmmmmk.
..kmmmmmk..
..kmmmmmk..
...kkkkk...
""")])
