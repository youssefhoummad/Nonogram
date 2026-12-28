"""Expert scenes, batch 2."""
import art15 as A


def garden():
    g = A.blank()
    A.rect(g, 0, 0, 14, 3, '9')
    A.rect(g, 1, 1, 3, 2, 'c')
    A.put(g, 11, 0, '7')
    A.put(g, 12, 0, '7')
    A.rect(g, 0, 13, 14, 14, 'a')
    A.rect(g, 3, 8, 3, 12, '2')
    A.ellipse(g, 3, 6, 2, 2, 'b')
    A.rect(g, 11, 9, 11, 12, '2')
    A.ellipse(g, 11, 7, 2, 2, 'm')
    A.rect(g, 6, 12, 8, 14, 'j')
    A.put(g, 6, 10, '6')
    A.put(g, 8, 10, '7')
    A.put(g, 5, 11, 'a')
    A.put(g, 9, 11, 'a')
    return g


def beach():
    g = A.blank()
    A.rect(g, 0, 0, 14, 3, '9')
    A.rect(g, 1, 1, 4, 2, 'c')
    A.put(g, 12, 0, '7')
    A.put(g, 13, 0, '7')
    A.rect(g, 0, 11, 14, 12, '8')
    A.rect(g, 0, 13, 14, 14, 'j')
    A.rect(g, 4, 5, 4, 9, '3')
    A.tri(g, 1, 5, 7, 3, '6')
    A.put(g, 1, 4, '6')
    A.put(g, 7, 4, '6')
    A.rect(g, 9, 8, 12, 9, 'c')
    A.put(g, 10, 8, 'c')
    A.put(g, 6, 12, '9')
    A.put(g, 9, 10, '8')
    A.put(g, 11, 10, '8')
    A.put(g, 8, 13, '9')
    return g


def market():
    g = A.blank()
    A.rect(g, 0, 0, 14, 3, '9')
    A.rect(g, 2, 1, 4, 2, 'c')
    A.put(g, 11, 0, '7')
    A.put(g, 12, 0, '7')
    A.rect(g, 0, 13, 14, 14, 'j')
    A.rect(g, 2, 4, 12, 4, '6')
    A.rect(g, 4, 4, 5, 4, 'c')
    A.rect(g, 8, 4, 9, 4, 'c')
    A.rect(g, 2, 5, 2, 12, '3')
    A.rect(g, 12, 5, 12, 12, '3')
    A.rect(g, 3, 9, 11, 11, '2')
    A.put(g, 5, 8, '6')
    A.put(g, 7, 8, '7')
    A.put(g, 9, 8, 'a')
    A.put(g, 6, 12, '3')
    A.put(g, 9, 12, '3')
    return g


def tent():
    g = A.blank()
    A.rect(g, 0, 0, 14, 3, '9')
    A.rect(g, 1, 1, 3, 2, 'c')
    A.put(g, 12, 0, '7')
    A.put(g, 13, 0, '7')
    A.rect(g, 0, 13, 14, 14, 'j')
    A.tri(g, 2, 4, 12, 12, 'k')
    A.rect(g, 8, 4, 8, 12, '3')
    A.tri(g, 7, 8, 9, 12, '3', apex='top')
    A.put(g, 2, 12, '3')
    A.put(g, 12, 12, '3')
    A.put(g, 0, 11, 'j')
    A.put(g, 14, 11, 'j')
    return g


def watertower():
    g = A.blank()
    A.rect(g, 0, 0, 14, 3, '9')
    A.rect(g, 2, 1, 5, 2, 'c')
    A.put(g, 12, 0, '7')
    A.put(g, 13, 0, '7')
    A.rect(g, 0, 13, 14, 14, 'a')
    A.rect(g, 3, 4, 11, 7, 'd')
    A.rect(g, 3, 4, 11, 4, 'e')
    A.line(g, 4, 8, 4, 12, 'e')
    A.line(g, 10, 8, 10, 12, 'e')
    A.line(g, 4, 9, 10, 12, 'e')
    A.line(g, 5, 10, 5, 12, 'e')
    A.rect(g, 6, 1, 8, 2, 'e')
    A.put(g, 5, 6, '9')
    A.put(g, 8, 6, '9')
    A.put(g, 0, 11, 'a')
    A.put(g, 14, 11, 'a')
    A.put(g, 6, 12, 'a')
    A.put(g, 8, 12, 'a')
    return g


def train():
    g = A.blank()
    A.rect(g, 0, 0, 14, 3, '9')
    A.rect(g, 1, 1, 3, 2, 'c')
    A.put(g, 12, 0, '7')
    A.put(g, 13, 0, '7')
    A.rect(g, 0, 14, 14, 14, 'j')
    A.rect(g, 0, 12, 14, 12, '3')
    for _x in (1, 3, 6, 9, 12):
        A.put(g, _x, 13, 'j')
    A.rect(g, 2, 7, 8, 11, '6')
    A.rect(g, 2, 7, 8, 7, '1')
    A.rect(g, 3, 9, 5, 10, '9')
    A.rect(g, 4, 4, 5, 6, '3')
    A.rect(g, 9, 9, 13, 10, '8')
    A.rect(g, 9, 9, 13, 9, '1')
    A.put(g, 3, 12, '1')
    A.put(g, 7, 12, '1')
    A.put(g, 11, 11, '1')
    return g


def plane():
    g = A.blank()
    A.rect(g, 0, 0, 14, 4, '9')
    A.rect(g, 1, 1, 3, 1, 'c')
    A.rect(g, 11, 1, 13, 2, 'c')
    A.put(g, 7, 0, '7')
    A.rect(g, 0, 13, 14, 14, 'a')
    A.rect(g, 2, 7, 12, 8, 'c')
    A.put(g, 1, 7, 'c')
    A.tri(g, 5, 4, 9, 6, 'd')
    A.rect(g, 9, 9, 11, 10, 'd')
    A.put(g, 3, 7, '9')
    A.put(g, 4, 7, '9')
    A.put(g, 12, 7, '6')
    A.put(g, 0, 11, 'a')
    A.put(g, 14, 11, 'a')
    A.put(g, 6, 12, 'a')
    A.put(g, 8, 12, 'a')
    return g


def rainbow():
    g = A.blank()
    A.rect(g, 0, 0, 14, 3, '9')
    A.rect(g, 1, 1, 3, 2, 'c')
    A.put(g, 12, 0, '7')
    A.put(g, 13, 0, '7')
    A.rect(g, 0, 13, 14, 14, 'a')
    A.ring(g, 7, 12, 7, 7, '6', w=1.5)
    A.ring(g, 7, 12, 6, 6, '7', w=1.2)
    A.ring(g, 7, 12, 5, 5, '8', w=1.2)
    A.rect(g, 0, 11, 2, 12, 'b')
    A.rect(g, 13, 11, 14, 12, 'b')
    A.put(g, 11, 4, '9')
    A.put(g, 10, 4, '9')
    A.put(g, 12, 5, '9')
    return g


FIGS = [
    ('حديقة', 'مناظر', 4, True, garden),
    ('شاطئ', 'مناظر', 4, True, beach),
    ('سوق', 'مناظر', 4, True, market),
    ('خيمة', 'مناظر', 4, True, tent),
    ('برج ماء', 'مناظر', 4, True, watertower),
    ('قطار', 'مناظر', 4, True, train),
    ('طائرة', 'مناظر', 4, True, plane),
    ('قوس قزح', 'مناظر', 4, True, rainbow),
]
