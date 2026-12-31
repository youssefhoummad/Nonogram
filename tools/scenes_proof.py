# -*- coding: utf-8 -*-
"""Five صعب pictures redrawn as detailed scenes in the legacy expert style."""

S1 = dict(
    name='قطة', cat='حيوانات',
    palette=dict(w='#EFE3CC', v='#E4D6BC', f='#FFFFFF', s='#8CCBF0', y='#F5C518', d='#8A5A3C',
                 n='#7A4B2E', r='#C0392B', p='#E8A93A', k='#6E6E76', t='#F4F4F0', m='#E87AA5',
                 c='#FFFFFF'),
    texture=[('w', 'v', 30, 11), ('d', 'n', 28, 23), ('s', 'c', 22, 37)],
    ink=set('ktmyfcr'),
    art="""
wwwwwwwwwwwwwww
wffffffwwwwwwww
wfsyysfwwwwwwww
wfssssfwwwwwwww
wffffffwwwwwwww
wwwwwwkkwwkkwww
wwwwwwkkkkkkwww
wwwwwwkytytkwww
wwwwwwktnttkwww
wwwwwkkkkkkkkww
wwwwkkkkkkkkkkw
wwwwkttkkktkwww
wwwkkkkkkkkkkww
ddddkkkkkkkkddd
ddrrrddrrrddrrd
""")

S2 = dict(
    name='بومة', cat='حيوانات',
    palette=dict(n='#2F3B6B', x='#26305A', m='#F5E9A0', w='#FFFFFF', t='#6B4A2F', T='#5A3D26',
                 l='#2F6B4A', q='#8A4A1E', B='#B8722F', b='#E8C98A', e='#F5C518', p='#2B2F36',
                 k='#E8A93A'),
    texture=[('n', 'x', 32, 7), ('t', 'T', 26, 19)],
    ink=set('qBbepktlmw'),
    art="""
nnwwnnnnnnnnnnn
nnnnnnnnnnnmmmn
nnnnnnnnnnnmmmn
nnnnnnnnnnnnnwn
nnnnnnnnnnnnnnn
nnnnqqnnnqqnnnn
nnnnBBBBBBBnnnn
nnnnBepBepBnnnn
nnnnBepBepBnnnn
nnnnBBBkBBBnnnn
nnnBBbbbbbBBnnn
nnnBBbbbbbBBnnn
nnnnBbbbbbBnnnn
lltttttttttttll
lllltttttttllll
""")

S3 = dict(
    name='صياد', cat='أشخاص',
    palette=dict(s='#8CCBF0', S='#A8DCF5', u='#F5C518', c='#FFFFFF', z='#C98A55', b='#3F6BB5',
                 h='#E8C98A', r='#2B2F36', v='#8A5A3C', V='#7A4B2E', w='#7FD3E0', W='#5FBCCB',
                 f='#B8C93A', t='#C0392B', n='#2B2F36'),
    texture=[('s', 'S', 26, 5), ('w', 'W', 30, 13), ('v', 'V', 24, 29)],
    ink=set('uzbhrvwftc'),
    art="""
sssssssssssssss
suuusssssssssss
suuussssssscccs
sssssssssssssrs
suuussssssssrss
ssshhhhhrssssss
ssssznzsssrssss
sssbbbbbbsrssss
sssbbbbbzssssss
sssbbbbbsssssss
ssvvvvvvvvvssss
wwvvvvvvvvvwwww
wwwwvvvvvwwwwww
wwwwwwwwwwwwwww
wwffwwwwwwwffww
""")

S4 = dict(
    name='كأس شاي', cat='طعام',
    palette=dict(w='#EFE3CC', v='#E4D6BC', t='#8A5A3C', n='#7A4B2E', y='#C9A55A', g='#E8F4F8',
                 a='#B8722F', m='#3F9B58', s='#FFFFFF', p='#B8C0C8', P='#9AA4AE', u='#F2E8D5',
                 o='#D5DBD5'),
    texture=[('w', 'v', 30, 41), ('t', 'n', 28, 53), ('p', 'P', 24, 61)],
    ink=set('gampsuy'),
    art="""
wwwwwwwwwwwwwww
wwwwswwwwwwwwww
wwwwwswwwwwwwww
wwwwswwwwwwwwww
wwwgggwwwwwwwww
wwwgmgwwwwwwwww
wwwgagwwwwwwwww
wwwgagwwpppwwww
wwwgagwpppppppw
wwwgggwwppppppw
wwwgggwwwwwwwww
wwyymmyyoyyyyyy
ttttttttttttttt
ttttttttttttttt
ttttttttttttttt
""")

S5 = dict(
    name='فيل', cat='حيوانات',
    palette=dict(s='#8CCBF0', S='#A8DCF5', u='#F5C518', g='#3F9B58', d='#B8C93A', e='#8A8F98',
                 q='#6E737C', k='#F4F4F0', t='#6B4A2F', T='#5A3D26', l='#2F6B4A', n='#2B2F36',
                 b='#C9A55A', B='#B8954A'),
    texture=[('s', 'S', 26, 71), ('t', 'T', 26, 83), ('b', 'B', 30, 97)],
    ink=set('eqktlnb'),
)
S5['art'] = "\n" + "\n".join([
    "s" * 15,
    "s" * 10 + "llll" + "s",
    "s" * 9 + "llllll",
    "s" * 9 + "llllll",
    "s" * 10 + "llll" + "s",
    "s" * 11 + "t" + "s" * 3,
    "s" * 11 + "t" + "s" * 3,
    "s" + "e" * 9 + "s" + "t" + "s" * 3,
    "s" + "e" * 6 + "qq" + "e" + "s" + "t" + "s" * 3,
    "s" + "e" * 6 + "q" + "e" + "ss" + "t" + "s" * 3,
    "s" + "e" * 5 + "ss" + "e" + "k" + "s" + "t" + "s" * 3,
    "ss" + "e" + "s" + "e" + "s" * 4 + "e" + "s" * 5,
    "g" * 15,
    "ggdggdggdggdggg",
    "b" * 15,
])
