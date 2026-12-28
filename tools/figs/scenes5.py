"""Expert scenes, batch 4."""
import art15 as A


def bridge():
    g = A.blank()
    A.rect(g, 0, 11, 14, 12, '8')
    A.rect(g, 0, 13, 14, 14, 'i')
    A.rect(g, 1, 0, 2, 10, 'e')
    A.rect(g, 12, 0, 13, 10, 'e')
    A.rect(g, 1, 6, 13, 7, 'd')
    A.rect(g, 1, 6, 13, 6, 'e')
    A.rect(g, 3, 8, 4, 10, 'd')
    A.rect(g, 10, 8, 11, 10, 'd')
    A.ring(g, 7, 10, 4, 4, 'd', w=1.2)
    A.put(g, 7, 5, '6')
    A.put(g, 6, 4, '6')
    A.put(g, 8, 4, '6')
    A.put(g, 0, 9, '8')
    return g


def river():
    g = A.blank()
    A.rect(g, 0, 9, 14, 12, '8')
    A.rect(g, 0, 13, 14, 14, 'i')
    A.rect(g, 2, 6, 3, 8, '2')
    A.ellipse(g, 2, 4, 2, 2, 'b')
    A.rect(g, 11, 7, 12, 8, '2')
    A.ellipse(g, 11, 5, 2, 2, 'a')
    A.rect(g, 6, 8, 9, 8, '2')
    A.put(g, 7, 7, '3')
    A.put(g, 0, 3, 'b')
    A.put(g, 14, 3, 'a')
    A.put(g, 5, 10, '9')
    A.put(g, 9, 11, '9')
    A.put(g, 3, 0, 'b')
    A.put(g, 13, 0, 'a')
    A.put(g, 2, 1, 'b')
    A.put(g, 11, 2, 'a')
    return g


def castle():
    g = A.blank()
    A.rect(g, 0, 13, 14, 14, 'a')
    A.rect(g, 3, 6, 11, 12, 'd')
    A.rect(g, 2, 4, 4, 12, 'e')
    A.rect(g, 10, 6, 12, 12, 'e')
    A.put(g, 2, 3, 'e')
    A.put(g, 4, 3, 'e')
    A.put(g, 10, 5, 'e')
    A.put(g, 12, 5, 'e')
    A.rect(g, 6, 9, 8, 12, '3')
    A.put(g, 5, 7, '9')
    A.put(g, 9, 7, '9')
    A.put(g, 7, 2, '6')
    A.put(g, 7, 1, '6')
    A.put(g, 7, 0, '6')
    A.put(g, 0, 11, 'a')
    A.put(g, 14, 11, 'a')
    return g


def factory():
    g = A.blank()
    A.rect(g, 0, 13, 14, 14, 'd')
    A.rect(g, 2, 7, 12, 12, 'e')
    A.rect(g, 2, 7, 12, 7, '3')
    A.rect(g, 3, 9, 5, 10, '9')
    A.rect(g, 7, 9, 9, 10, '9')
    A.rect(g, 10, 9, 12, 10, '9')
    A.rect(g, 3, 3, 4, 6, '1')
    A.rect(g, 9, 2, 10, 6, '1')
    A.put(g, 3, 2, 'd')
    A.put(g, 4, 1, 'd')
    A.put(g, 9, 1, 'd')
    A.put(g, 10, 0, 'd')
    A.put(g, 0, 12, 'd')
    A.put(g, 14, 12, 'd')
    return g


def library():
    g = A.blank()
    A.rect(g, 0, 13, 14, 14, 'j')
    A.rect(g, 2, 5, 12, 12, 'k')
    A.tri(g, 1, 5, 13, 2, '6')
    A.rect(g, 4, 6, 5, 12, 'c')
    A.rect(g, 7, 6, 8, 12, 'c')
    A.rect(g, 10, 6, 11, 12, 'c')
    A.rect(g, 4, 9, 5, 9, '8')
    A.rect(g, 7, 9, 8, 9, '8')
    A.rect(g, 10, 9, 11, 9, '8')
    A.rect(g, 6, 10, 9, 12, '2')
    A.put(g, 7, 1, 'l')
    A.put(g, 7, 0, 'l')
    A.put(g, 0, 12, 'j')
    A.put(g, 14, 12, 'j')
    A.rect(g, 10, 0, 11, 1, '6')
    A.put(g, 11, 0, '6')
    return g


def hospital():
    g = A.blank()
    A.rect(g, 0, 13, 14, 14, 'd')
    A.rect(g, 2, 4, 12, 12, 'c')
    A.rect(g, 2, 4, 12, 5, 'e')
    A.rect(g, 4, 7, 6, 8, '6')
    A.rect(g, 5, 6, 5, 9, '6')
    A.rect(g, 3, 7, 4, 8, '9')
    A.rect(g, 10, 7, 11, 8, '9')
    A.rect(g, 3, 10, 4, 11, '9')
    A.rect(g, 10, 10, 11, 11, '9')
    A.rect(g, 8, 10, 10, 12, '2')
    A.put(g, 11, 11, '6')
    A.put(g, 11, 12, '6')
    A.rect(g, 7, 0, 7, 3, 'e')
    A.put(g, 7, 0, '6')
    A.rect(g, 10, 1, 11, 3, 'e')
    A.put(g, 0, 12, 'd')
    A.put(g, 14, 12, 'd')
    return g


def nightmosque():
    g = A.blank()
    A.ellipse(g, 11, 2, 2, 2, 'o')
    A.put(g, 3, 1, 'o')
    A.put(g, 1, 4, 'o')
    A.put(g, 13, 5, 'o')
    A.rect(g, 0, 13, 14, 14, '3')
    A.rect(g, 2, 9, 11, 12, 'k')
    A.ellipse(g, 6, 8, 4, 3, 'i')
    A.put(g, 6, 5, 'i')
    A.rect(g, 12, 4, 13, 12, 'k')
    A.tri(g, 12, 4, 13, 3, 'i')
    A.put(g, 12, 1, 'k')
    A.put(g, 13, 1, 'k')
    A.put(g, 12, 0, 'i')
    A.rect(g, 5, 11, 6, 12, '3')
    A.put(g, 4, 10, '7')
    A.put(g, 8, 10, '7')
    return g


def snowman():
    g = A.blank()
    A.rect(g, 0, 13, 14, 14, 'c')
    A.ellipse(g, 7, 10, 4, 3, 'c')
    A.ellipse(g, 7, 6, 3, 2, 'c')
    A.ellipse(g, 7, 3, 2, 2, 'c')
    A.put(g, 6, 3, '1')
    A.put(g, 8, 3, '1')
    A.put(g, 7, 4, 'h')
    A.put(g, 7, 6, '1')
    A.put(g, 7, 8, '1')
    A.put(g, 6, 9, '1')
    A.put(g, 8, 9, '1')
    A.put(g, 6, 1, '3')
    A.put(g, 8, 1, '3')
    A.put(g, 7, 0, '3')
    A.put(g, 2, 6, '2')
    A.put(g, 12, 7, '2')
    A.put(g, 0, 11, '9')
    A.put(g, 14, 11, '9')
    return g


FIGS = [
    ('جسر', 'مناظر', 4, True, bridge),
    ('نهر', 'مناظر', 4, True, river),
    ('قلعة', 'مناظر', 4, True, castle),
    ('مصنع', 'مناظر', 4, True, factory),
    ('مكتبة', 'مناظر', 4, True, library),
    ('مستشفى', 'مناظر', 4, True, hospital),
    ('مسجد ليلا', 'مناظر', 4, True, nightmosque),
    ('رجل ثلج', 'مناظر', 4, True, snowman),
]
