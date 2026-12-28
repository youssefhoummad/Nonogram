"""Expert scenes, batch 3: the subject itself spans the frame, the sky is the
background colour, the ground is a band at the bottom."""
import art15 as A


def bus():
    g = A.blank()
    A.rect(g, 0, 13, 14, 14, 'd')
    A.rect(g, 1, 5, 13, 12, '7')
    A.rect(g, 1, 5, 13, 6, '1')
    A.rect(g, 2, 7, 4, 8, '9')
    A.rect(g, 6, 7, 8, 9, '9')
    A.rect(g, 10, 7, 12, 9, '9')
    A.rect(g, 11, 10, 13, 12, '9')
    A.put(g, 3, 13, '1')
    A.put(g, 9, 13, '1')
    A.rect(g, 0, 2, 0, 12, 'e')
    A.rect(g, 0, 2, 2, 2, '6')
    A.put(g, 0, 1, '6')
    A.put(g, 1, 1, '7')
    A.put(g, 0, 0, '6')
    return g


def lighthouse():
    g = A.blank()
    A.rect(g, 0, 12, 14, 12, 'i')
    A.rect(g, 0, 13, 14, 14, '8')
    A.rect(g, 5, 2, 9, 11, 'c')
    A.rect(g, 6, 1, 8, 1, '7')
    A.put(g, 7, 0, '7')
    A.rect(g, 4, 2, 10, 2, '1')
    A.rect(g, 6, 5, 8, 6, '6')
    A.rect(g, 6, 8, 8, 9, '6')
    A.put(g, 4, 4, '7')
    A.put(g, 3, 3, '7')
    A.put(g, 10, 4, '7')
    A.put(g, 0, 10, 'i')
    return g


def gate():
    g = A.blank()
    A.rect(g, 0, 13, 14, 14, 'j')
    A.rect(g, 2, 3, 12, 4, 'u')
    A.rect(g, 3, 5, 4, 12, 's')
    A.rect(g, 10, 5, 11, 12, 's')
    A.tri(g, 3, 5, 11, 2, 'u')
    A.rect(g, 5, 6, 9, 12, '2')
    A.put(g, 7, 7, 'l')
    A.put(g, 7, 9, 'l')
    A.put(g, 7, 0, 'u')
    A.put(g, 6, 1, 'u')
    A.put(g, 8, 1, 'u')
    A.put(g, 2, 7, 'l')
    A.put(g, 2, 8, 'l')
    A.rect(g, 0, 11, 2, 12, 's')
    A.rect(g, 12, 11, 14, 12, 's')
    return g


def cafe():
    g = A.blank()
    A.rect(g, 0, 13, 14, 14, 'j')
    A.rect(g, 6, 1, 7, 1, '3')
    A.rect(g, 2, 2, 11, 3, '6')
    A.rect(g, 4, 2, 5, 3, 'c')
    A.rect(g, 8, 2, 9, 3, 'c')
    A.rect(g, 6, 4, 7, 12, '3')
    A.rect(g, 3, 8, 10, 9, 'c')
    A.rect(g, 2, 10, 11, 11, '2')
    A.rect(g, 3, 12, 3, 12, '3')
    A.rect(g, 10, 12, 10, 12, '3')
    A.put(g, 4, 8, '6')
    A.put(g, 9, 8, '7')
    A.put(g, 6, 0, '3')
    A.put(g, 0, 12, 'j')
    A.put(g, 14, 12, 'j')
    return g


def school():
    g = A.blank()
    A.rect(g, 0, 13, 14, 14, 'a')
    A.rect(g, 2, 6, 12, 12, 'k')
    A.tri(g, 1, 6, 13, 4, '6')
    A.rect(g, 6, 8, 8, 12, '2')
    A.rect(g, 3, 8, 4, 9, '9')
    A.rect(g, 10, 8, 11, 9, '9')
    A.rect(g, 3, 11, 4, 12, '9')
    A.rect(g, 10, 11, 11, 12, '9')
    A.rect(g, 7, 0, 7, 5, 'e')
    A.rect(g, 8, 0, 10, 1, '6')
    A.put(g, 7, 0, 'e')
    A.put(g, 0, 12, 'a')
    A.put(g, 14, 12, 'a')
    return g


def clocktower():
    g = A.blank()
    A.rect(g, 0, 13, 14, 14, 'j')
    A.rect(g, 4, 3, 10, 12, 'u')
    A.rect(g, 4, 3, 10, 4, 's')
    A.ellipse(g, 7, 7, 2, 2, 'c')
    A.put(g, 7, 6, '1')
    A.put(g, 8, 7, '1')
    A.tri(g, 4, 3, 10, 0, '6')
    A.put(g, 7, 0, '6')
    A.put(g, 11, 0, '6')
    A.put(g, 11, 1, '6')
    A.rect(g, 6, 10, 8, 12, '3')
    A.put(g, 0, 11, 'j')
    A.put(g, 14, 11, 'j')
    return g


def oasis():
    g = A.blank()
    A.rect(g, 0, 13, 14, 14, 'j')
    A.ellipse(g, 7, 12, 4, 1, '8')
    A.rect(g, 3, 6, 4, 12, '2')
    A.line(g, 3, 5, 0, 3, 'a')
    A.line(g, 4, 5, 7, 3, 'a')
    A.line(g, 3, 5, 1, 7, 'a')
    A.put(g, 0, 3, 'a')
    A.put(g, 7, 3, 'a')
    A.put(g, 1, 1, 'a')
    A.put(g, 6, 1, 'a')
    A.put(g, 2, 2, 'a')
    A.rect(g, 10, 7, 11, 12, '2')
    A.line(g, 10, 6, 8, 4, 'b')
    A.line(g, 11, 6, 13, 4, 'b')
    A.put(g, 13, 4, 'b')
    A.put(g, 8, 4, 'b')
    A.put(g, 12, 0, 'b')
    A.put(g, 9, 1, 'b')
    return g


def ship():
    g = A.blank()
    A.rect(g, 0, 11, 14, 12, '8')
    A.rect(g, 0, 13, 14, 14, 'i')
    A.rect(g, 2, 8, 12, 10, '1')
    A.rect(g, 3, 7, 11, 7, 'c')
    A.rect(g, 5, 3, 6, 6, '6')
    A.rect(g, 8, 4, 9, 6, '6')
    A.put(g, 5, 2, 'd')
    A.put(g, 6, 2, 'd')
    A.put(g, 5, 1, 'd')
    A.put(g, 6, 1, 'd')
    A.put(g, 5, 0, 'd')
    A.put(g, 0, 10, '8')
    A.put(g, 14, 10, '8')
    return g


FIGS = [
    ('حافلة', 'مناظر', 4, True, bus),
    ('منارة', 'مناظر', 4, True, lighthouse),
    ('باب قديم', 'مناظر', 4, True, gate),
    ('مقهى', 'مناظر', 4, True, cafe),
    ('مدرسة', 'مناظر', 4, True, school),
    ('برج ساعة', 'مناظر', 4, True, clocktower),
    ('واحة', 'مناظر', 4, True, oasis),
    ('سفينة', 'مناظر', 4, True, ship),
]
