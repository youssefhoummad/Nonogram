"""صعب batch in the sparse detailed style: outlines with real thickness, small
separate parts, single-cell accents, background elements. Every figure is measured
with grade.py: unique solution, app rules, and the plain line solver must fail.
"""
import art15 as A


def cat():
    g = A.blank()
    A.ring(g, 6, 5, 3.5, 3, 'd', 1.8)           # head, off centre
    A.put(g, 3, 1, 'd'); A.put(g, 4, 1, 'd'); A.put(g, 4, 2, 'd')   # left ear
    A.put(g, 9, 2, 'd')                                             # right ear, lower
    A.put(g, 4, 5, '1'); A.put(g, 8, 5, '1')    # eyes
    A.put(g, 6, 6, 'f')                          # nose
    A.put(g, 5, 7, '1'); A.put(g, 7, 7, '1')
    A.put(g, 1, 5, '1')                          # one whisker side only
    A.ring(g, 7, 10, 3, 2.5, 'd', 1.8)           # body
    A.put(g, 5, 12, 'd'); A.put(g, 6, 12, 'd')
    A.put(g, 9, 12, 'd'); A.put(g, 10, 12, 'd'); A.put(g, 11, 12, 'd')
    A.line(g, 10, 9, 13, 6, 'd')                 # tail up to the right
    A.put(g, 13, 7, 'd'); A.put(g, 12, 5, 'd')
    A.rect(g, 1, 14, 6, 14, 'a')                 # ground, two lengths
    A.rect(g, 10, 14, 13, 14, 'a')
    A.put(g, 12, 2, '7'); A.put(g, 13, 3, '7'); A.put(g, 12, 3, '7')  # sun
    A.put(g, 1, 10, 'a'); A.put(g, 2, 11, 'a')
    A.put(g, 8, 9, 'f')                          # patch on the flank
    return g


def fish():
    g = A.blank()
    A.ring(g, 6, 7, 5, 4, 'h', 1.8)            # body
    A.put(g, 4, 6, '1')                         # eye
    A.put(g, 5, 8, '1'); A.put(g, 6, 9, '1')    # mouth
    A.rect(g, 12, 6, 13, 8, '6')                # tail
    A.put(g, 11, 5, '6'); A.put(g, 11, 9, '6')
    A.put(g, 3, 3, '8'); A.put(g, 3, 4, '8'); A.put(g, 4, 3, '8')
    A.put(g, 4, 11, '8'); A.put(g, 5, 11, '8'); A.put(g, 5, 12, '8')
    A.put(g, 2, 9, '8')
    A.rect(g, 0, 13, 14, 14, '9')               # water
    A.put(g, 9, 2, '9'); A.put(g, 1, 2, '9'); A.put(g, 10, 4, '9')
    A.put(g, 7, 1, '9')
    A.put(g, 0, 0, '9'); A.put(g, 1, 0, '9'); A.put(g, 14, 0, '9')
    A.put(g, 13, 1, '9')
    return g


def butterfly():
    g = A.blank()
    A.rect(g, 7, 4, 7, 11, '1')                 # body
    A.put(g, 7, 3, '1'); A.put(g, 6, 2, '1'); A.put(g, 8, 2, '1')
    A.ring(g, 4, 5, 3, 2.5, 'g', 1.8)           # upper wings
    A.ring(g, 10, 5, 3, 2.5, 'g', 1.8)
    A.ring(g, 4, 10, 2.5, 2.5, 'f', 1.8)        # lower wings
    A.ring(g, 10, 10, 2.5, 2.5, 'f', 1.8)
    A.put(g, 4, 5, '7'); A.put(g, 10, 5, '7')   # spots
    A.put(g, 4, 10, '7'); A.put(g, 10, 10, '7')
    A.rect(g, 0, 14, 5, 14, 'a')                # grass
    A.rect(g, 9, 14, 14, 14, 'a')
    A.put(g, 1, 1, 'a'); A.put(g, 13, 1, 'a'); A.put(g, 2, 13, 'a')
    A.put(g, 0, 0, 'a'); A.put(g, 14, 0, 'a'); A.put(g, 1, 0, 'a')
    return g


def key():
    g = A.blank()
    A.ring(g, 4, 5, 3.5, 3.5, 'l', 1.8)          # bow
    A.put(g, 4, 5, '.'); A.put(g, 4, 4, '.')
    A.rect(g, 7, 4, 12, 5, 'l')                  # shaft
    A.put(g, 10, 6, 'l'); A.put(g, 12, 6, 'l')   # teeth
    A.put(g, 9, 7, 'l'); A.put(g, 11, 7, 'l')
    A.put(g, 2, 11, 'l'); A.put(g, 3, 12, 'l')   # stray bits
    A.rect(g, 0, 14, 14, 14, 'd')                # table edge
    A.put(g, 13, 9, 'l'); A.put(g, 13, 10, 'l')
    A.rect(g, 5, 0, 9, 0, 'd'); A.put(g, 0, 0, 'd'); A.put(g, 14, 0, 'd')
    A.put(g, 1, 13, 'd'); A.put(g, 13, 13, 'd')
    return g


FIGS = [
    ('قطة', 'حيوان', 3, False, cat),
    ('سمكة', 'حيوان', 3, False, fish),
    ('فراشة', 'حشرات', 3, False, butterfly),
    ('مفتاح', 'أشياء', 3, False, key),
]
