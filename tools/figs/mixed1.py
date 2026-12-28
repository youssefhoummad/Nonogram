"""Pig, duck, hedgehog, gazelle, then four people. 15x15."""
import art15 as A


def pig():
    g = A.blank()
    A.rect(g, 0, 13, 14, 14, 'a')
    A.ellipse(g, 7, 7, 5, 5, 'f')
    A.tri(g, 3, 0, 4, 3, 'f')
    A.tri(g, 10, 1, 11, 4, 'f')
    A.put(g, 3, 0, 'f')
    A.put(g, 11, 1, 'f')
    A.put(g, 5, 6, '1')
    A.put(g, 9, 6, '1')
    A.ellipse(g, 7, 9, 2, 1, 'p')
    A.put(g, 6, 9, '1')
    A.put(g, 8, 9, '1')
    A.line(g, 0, 8, 2, 8, 'f')
    A.put(g, 0, 9, 'f')
    A.put(g, 14, 7, 'f')
    return g


def duck():
    g = A.blank()
    A.rect(g, 0, 12, 14, 14, '8')
    A.ellipse(g, 8, 8, 4, 4, '7')
    A.ellipse(g, 5, 4, 3, 3, '7')
    A.rect(g, 1, 4, 2, 5, 'h')
    A.put(g, 0, 4, 'h')
    A.put(g, 0, 5, 'h')
    A.put(g, 5, 3, '1')
    A.put(g, 4, 3, '1')
    A.put(g, 9, 6, '7')
    A.put(g, 11, 10, 'h')
    A.put(g, 12, 11, 'h')
    A.put(g, 7, 0, '7')
    return g


def hedgehog():
    g = A.blank()
    A.rect(g, 0, 13, 14, 14, 'a')
    A.ellipse(g, 7, 9, 5, 4, '2')
    for (x, y) in [(3, 7), (5, 6), (7, 5), (9, 6), (11, 7), (4, 9), (10, 9), (6, 4), (8, 4)]:
        A.put(g, x, y, '3')
    A.ellipse(g, 11, 10, 2, 2, 'k')
    A.put(g, 12, 9, '1')
    A.put(g, 13, 10, '3')
    A.put(g, 2, 12, '1')
    A.put(g, 3, 12, '1')
    A.put(g, 6, 1, '3')
    A.put(g, 8, 0, '3')
    A.put(g, 5, 2, '3')
    A.put(g, 9, 1, '3')
    A.put(g, 7, 3, '3')
    return g


def gazelle():
    g = A.blank()
    A.rect(g, 0, 13, 14, 14, 'j')
    A.rect(g, 6, 8, 8, 13, 's')
    A.ellipse(g, 7, 5, 3, 3, 's')
    A.tri(g, 4, 0, 5, 4, 's')
    A.tri(g, 10, 0, 11, 4, 's')
    A.line(g, 5, 0, 4, 3, '3')
    A.line(g, 10, 0, 11, 3, '3')
    A.put(g, 6, 4, '1')
    A.put(g, 9, 4, '1')
    A.put(g, 7, 7, '3')
    A.put(g, 2, 11, 'j')
    A.put(g, 13, 12, 'j')
    return g


def man():
    g = A.blank()
    A.rect(g, 0, 13, 14, 14, 'a')
    A.ellipse(g, 7, 3, 2, 2, '4')
    A.rect(g, 5, 1, 9, 1, '3')
    A.rect(g, 5, 5, 9, 10, '8')
    A.rect(g, 4, 6, 4, 9, '4')
    A.rect(g, 10, 6, 10, 8, '4')
    A.rect(g, 5, 11, 6, 12, '3')
    A.rect(g, 8, 11, 9, 12, '3')
    A.put(g, 6, 3, '1')
    A.put(g, 8, 3, '1')
    A.put(g, 7, 4, '3')
    A.put(g, 7, 0, '3')
    A.put(g, 6, 0, '3')
    A.put(g, 0, 10, 'a')
    A.put(g, 14, 11, 'a')
    return g


def woman():
    g = A.blank()
    A.rect(g, 0, 13, 14, 14, 'a')
    A.rect(g, 4, 2, 5, 6, '3')
    A.rect(g, 9, 1, 10, 6, '3')
    A.ellipse(g, 7, 3, 2, 2, '4')
    A.put(g, 6, 3, '1')
    A.put(g, 8, 3, '1')
    A.rect(g, 5, 6, 9, 10, '6')
    A.rect(g, 4, 11, 10, 12, '6')
    A.rect(g, 4, 6, 4, 8, '4')
    A.rect(g, 10, 7, 10, 9, '4')
    A.put(g, 7, 4, '3')
    A.put(g, 7, 0, '3')
    A.put(g, 6, 1, '3')
    A.put(g, 0, 9, 'a')
    A.put(g, 14, 8, 'a')
    return g


def child():
    g = A.blank()
    A.rect(g, 0, 13, 14, 14, 'a')
    A.ellipse(g, 6, 6, 2, 2, '4')
    A.rect(g, 4, 8, 8, 11, '7')
    A.rect(g, 3, 9, 3, 10, '4')
    A.rect(g, 9, 9, 9, 11, '4')
    A.rect(g, 4, 12, 5, 12, '3')
    A.rect(g, 7, 12, 8, 12, '3')
    A.put(g, 5, 6, '1')
    A.put(g, 7, 6, '1')
    A.ellipse(g, 11, 4, 2, 2, '6')
    A.line(g, 10, 6, 9, 8, '3')
    A.put(g, 11, 0, '6')
    A.put(g, 13, 2, '6')
    A.put(g, 0, 11, 'a')
    return g


def farmer():
    g = A.blank()
    A.rect(g, 0, 13, 14, 14, 'a')
    A.ellipse(g, 7, 4, 2, 2, '4')
    A.rect(g, 4, 1, 10, 2, 'j')
    A.rect(g, 5, 0, 9, 0, 'j')
    A.put(g, 6, 4, '1')
    A.put(g, 8, 4, '1')
    A.rect(g, 5, 6, 9, 10, 'm')
    A.rect(g, 4, 7, 4, 9, '4')
    A.rect(g, 10, 7, 11, 8, '4')
    A.line(g, 12, 6, 13, 12, '2')
    A.put(g, 13, 13, '2')
    A.rect(g, 5, 11, 6, 12, '3')
    A.rect(g, 8, 11, 9, 12, '3')
    A.put(g, 0, 12, 'a')
    A.put(g, 14, 5, '2')
    return g


def cook():
    g = A.blank()
    A.rect(g, 0, 13, 14, 14, 'a')
    A.rect(g, 5, 0, 9, 2, 'c')
    A.rect(g, 4, 2, 10, 3, 'c')
    A.ellipse(g, 7, 5, 2, 2, '4')
    A.put(g, 6, 5, '1')
    A.put(g, 8, 5, '1')
    A.rect(g, 5, 7, 9, 10, 'c')
    A.rect(g, 4, 8, 4, 9, '4')
    A.rect(g, 10, 8, 10, 10, '4')
    A.rect(g, 5, 11, 6, 12, '3')
    A.rect(g, 8, 11, 9, 12, '3')
    A.put(g, 7, 8, '6')
    A.put(g, 0, 9, 'a')
    A.put(g, 14, 10, 'a')
    return g


FIGS = [
    ('خنزير', 'حيوان', 3, False, pig),
    ('بطة', 'حيوان', 3, False, duck),
    ('قنفذ', 'حيوان', 3, False, hedgehog),
    ('غزال', 'حيوان', 3, False, gazelle),
    ('رجل', 'أنشطة', 3, False, man),
    ('امرأة', 'أنشطة', 3, False, woman),
    ('طفل', 'أنشطة', 3, False, child),
    ('فلاح', 'أنشطة', 3, False, farmer),
    ('طباخ', 'أنشطة', 3, False, cook),
]
