"""Scenes for the expert tier, 15x15, full-colour.
Template: sky rows 0-3 with clouds, subject rows 4-12, ground rows 13-14.
Keeps every row and column occupied, which the app requires, and keeps the fill
between 30% and 66%."""
import art15 as A

SKY = '#8CCBF0'


def house():
    g = A.blank()
    A.rect(g, 0, 0, 14, 3, '9')
    A.rect(g, 1, 1, 3, 2, 'c')
    A.rect(g, 10, 1, 12, 2, 'c')
    A.put(g, 6, 0, '7')
    A.put(g, 7, 0, '7')
    A.rect(g, 0, 14, 14, 14, 'a')
    A.rect(g, 3, 13, 11, 13, 'b')
    A.put(g, 6, 12, '3')
    A.put(g, 7, 12, '3')
    A.rect(g, 3, 7, 11, 11, 'k')
    A.tri(g, 2, 7, 12, 4, '6')
    A.rect(g, 9, 4, 10, 6, '2')
    A.rect(g, 6, 10, 8, 11, '3')
    A.rect(g, 4, 8, 5, 9, '8')
    A.rect(g, 9, 8, 10, 9, '8')
    return g


def mosque():
    g = A.blank()
    A.rect(g, 0, 0, 14, 3, '9')
    A.rect(g, 1, 1, 4, 2, 'c')
    A.put(g, 12, 0, '7')
    A.put(g, 13, 0, '7')
    A.rect(g, 0, 13, 14, 14, 'j')
    A.rect(g, 3, 9, 10, 11, 'c')
    A.ellipse(g, 6, 8, 3, 2, 'i')
    A.put(g, 6, 4, 'i')
    A.rect(g, 6, 5, 6, 6, 'i')
    A.rect(g, 12, 6, 13, 12, 'c')
    A.tri(g, 12, 6, 13, 4, 'i')
    A.rect(g, 5, 10, 6, 11, '3')
    A.put(g, 4, 10, '8')
    return g


def palm():
    g = A.blank()
    A.rect(g, 0, 0, 14, 2, '9')
    A.rect(g, 1, 0, 2, 1, 'c')
    A.rect(g, 11, 1, 13, 1, 'c')
    A.rect(g, 0, 13, 14, 14, 'j')
    A.rect(g, 7, 5, 8, 12, '2')
    A.put(g, 9, 4, '2')
    A.put(g, 9, 3, '2')
    A.line(g, 8, 3, 1, 3, 'a')
    A.line(g, 8, 3, 14, 2, 'a')
    A.line(g, 8, 3, 3, 4, 'a')
    A.line(g, 8, 3, 13, 4, 'a')
    A.put(g, 1, 2, 'a')
    A.put(g, 14, 1, 'a')
    A.put(g, 3, 3, 'a')
    A.put(g, 13, 3, 'a')
    A.put(g, 6, 6, '3')
    return g


def boat():
    g = A.blank()
    A.rect(g, 0, 0, 14, 2, '9')
    A.put(g, 12, 0, '7')
    A.put(g, 13, 0, '7')
    A.rect(g, 0, 14, 14, 14, '8')
    A.rect(g, 0, 13, 14, 13, 'i')
    A.rect(g, 0, 11, 14, 12, 'i')
    A.rect(g, 3, 9, 12, 10, '2')
    A.rect(g, 7, 3, 7, 9, '3')
    A.tri(g, 8, 3, 11, 8, 'c')
    A.put(g, 8, 3, 'c')
    return g


def mountain():
    g = A.blank()
    A.rect(g, 0, 0, 14, 3, '9')
    A.rect(g, 1, 1, 3, 2, 'c')
    A.put(g, 11, 0, '7')
    A.put(g, 12, 0, '7')
    A.rect(g, 0, 14, 14, 14, 'a')
    A.rect(g, 0, 13, 10, 13, 'b')
    A.put(g, 4, 12, 'b')
    A.put(g, 8, 12, 'b')
    A.rect(g, 0, 10, 14, 11, 'd')
    A.tri(g, 4, 10, 10, 4, 'd')
    A.tri(g, 5, 7, 9, 4, 'c')
    A.put(g, 7, 4, 'c')
    A.rect(g, 11, 11, 14, 11, 'e')
    A.put(g, 0, 9, 'd')
    A.put(g, 14, 9, 'e')
    return g


def lantern():
    g = A.blank()
    A.rect(g, 0, 0, 14, 3, '9')
    A.rect(g, 1, 1, 4, 2, 'c')
    A.put(g, 11, 0, '7')
    A.put(g, 12, 0, '7')
    A.rect(g, 0, 13, 14, 14, '3')
    A.rect(g, 7, 4, 7, 5, 'l')
    A.rect(g, 4, 6, 10, 7, 'l')
    A.rect(g, 5, 8, 9, 11, 'o')
    A.rect(g, 4, 12, 10, 12, 'l')
    A.put(g, 7, 8, 'h')
    A.put(g, 6, 9, '7')
    A.put(g, 8, 10, '7')
    A.put(g, 2, 8, 'l')
    A.put(g, 12, 9, 'l')
    return g


def well():
    g = A.blank()
    A.rect(g, 0, 0, 14, 3, '9')
    A.rect(g, 2, 1, 5, 2, 'c')
    A.put(g, 12, 0, '7')
    A.put(g, 13, 0, '7')
    A.rect(g, 0, 14, 14, 14, 'a')
    A.rect(g, 4, 13, 10, 13, 'b')
    A.put(g, 6, 12, 'b')
    A.put(g, 9, 12, 'b')
    A.rect(g, 3, 9, 11, 11, 'd')
    A.rect(g, 2, 8, 12, 8, 'e')
    A.rect(g, 3, 5, 3, 8, '2')
    A.rect(g, 11, 6, 11, 8, '2')
    A.tri(g, 1, 5, 11, 4, '6')
    A.rect(g, 7, 6, 7, 7, '2')
    A.rect(g, 6, 7, 8, 7, '3')
    A.put(g, 10, 4, '6')
    A.put(g, 0, 11, 'a')
    return g


def fountain():
    g = A.blank()
    A.rect(g, 0, 0, 14, 3, '9')
    A.rect(g, 2, 1, 4, 2, 'c')
    A.rect(g, 11, 1, 13, 2, 'c')
    A.put(g, 7, 0, '7')
    A.rect(g, 0, 13, 14, 14, 'j')
    A.rect(g, 2, 11, 12, 12, 'c')
    A.rect(g, 3, 10, 11, 10, '9')
    A.rect(g, 7, 5, 7, 9, 'c')
    A.put(g, 8, 4, '9')
    A.put(g, 9, 3, '9')
    A.put(g, 6, 6, '9')
    A.put(g, 8, 7, '9')
    A.put(g, 6, 8, '9')
    return g


FIGS = [
    ('منزل', 'مناظر', 4, True, house),
    ('مسجد', 'مناظر', 4, True, mosque),
    ('نخلة', 'مناظر', 4, True, palm),
    ('قارب', 'مناظر', 4, True, boat),
    ('جبل', 'مناظر', 4, True, mountain),
    ('فانوس', 'مناظر', 4, True, lantern),
    ('بئر', 'مناظر', 4, True, well),
    ('نافورة', 'مناظر', 4, True, fountain),
]
