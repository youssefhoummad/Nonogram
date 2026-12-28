"""Scenes, 15x15, level 4: full-colour, background painted behind the picture.
Template that keeps the frame covered: sky element at the top, subject in the
middle, ground band across the bottom."""
import art15 as A

SKY = '#8CCBF0'
NIGHT = '#1B2A4A'


def house():
    g = A.blank()
    A.rect(g, 0, 12, 14, 14, 'a')
    A.rect(g, 3, 7, 11, 11, 'k')
    A.tri(g, 2, 7, 12, 4, '6')
    A.rect(g, 9, 1, 10, 3, '2')
    A.put(g, 10, 0, 'd')
    A.put(g, 9, 0, 'd')
    A.rect(g, 6, 9, 8, 11, '3')
    A.rect(g, 4, 8, 5, 9, '9')
    A.rect(g, 9, 8, 10, 9, '9')
    A.ellipse(g, 1, 2, 1, 1, '7')
    A.put(g, 0, 3, '7')
    A.put(g, 14, 3, '7')
    return g


def mosque():
    g = A.blank()
    A.rect(g, 0, 12, 14, 14, 'j')
    A.rect(g, 2, 7, 11, 11, 'c')
    A.ellipse(g, 6, 6, 4, 3, 'i')
    A.put(g, 6, 2, 'i')
    A.rect(g, 6, 3, 6, 3, 'i')
    A.rect(g, 12, 3, 13, 11, 'c')
    A.tri(g, 12, 3, 13, 1, 'i')
    A.rect(g, 5, 9, 7, 11, '3')
    A.rect(g, 3, 8, 4, 9, '9')
    A.rect(g, 8, 8, 9, 9, '9')
    A.put(g, 0, 5, 'c')
    A.put(g, 14, 7, 'c')
    return g


def palm():
    g = A.blank()
    A.rect(g, 0, 12, 14, 14, 'j')
    A.rect(g, 7, 5, 8, 12, '2')
    A.put(g, 9, 4, '2')
    A.put(g, 9, 3, '2')
    A.line(g, 8, 4, 0, 1, 'a')
    A.line(g, 8, 4, 14, 2, 'a')
    A.line(g, 8, 4, 3, 0, 'a')
    A.line(g, 8, 4, 12, 0, 'a')
    A.put(g, 0, 1, 'a')
    A.put(g, 14, 2, 'a')
    A.put(g, 3, 0, 'a')
    A.put(g, 12, 0, 'a')
    A.put(g, 6, 5, '3')
    A.put(g, 9, 6, '3')
    return g


def boat():
    g = A.blank()
    A.rect(g, 0, 12, 14, 14, '8')
    A.rect(g, 2, 8, 12, 9, '2')
    A.put(g, 1, 8, '2')
    A.put(g, 13, 9, '2')
    A.rect(g, 7, 1, 7, 8, '3')
    A.tri(g, 8, 1, 11, 7, 'c')
    A.put(g, 8, 1, 'c')
    A.put(g, 11, 7, 'c')
    A.put(g, 12, 1, '6')
    A.put(g, 13, 0, '6')
    A.put(g, 0, 11, '8')
    return g


def mountain():
    g = A.blank()
    A.rect(g, 0, 11, 14, 14, 'a')
    A.tri(g, 1, 10, 13, 2, 'd')
    A.tri(g, 4, 6, 9, 2, 'c')
    A.put(g, 6, 2, 'c')
    A.put(g, 7, 3, 'c')
    A.put(g, 7, 0, '7')
    A.put(g, 0, 6, 'd')
    A.put(g, 14, 5, 'd')
    A.put(g, 2, 13, 'b')
    A.put(g, 11, 13, 'b')
    return g


def lantern():
    g = A.blank()
    A.rect(g, 0, 13, 14, 14, '3')
    A.rect(g, 7, 0, 7, 2, 'l')
    A.rect(g, 4, 3, 10, 4, 'l')
    A.rect(g, 5, 5, 9, 9, 'o')
    A.rect(g, 4, 10, 10, 11, 'l')
    A.put(g, 7, 5, 'h')
    A.put(g, 6, 6, '7')
    A.put(g, 7, 7, '7')
    A.put(g, 8, 8, '7')
    A.put(g, 2, 6, 'l')
    A.put(g, 12, 7, 'l')
    A.put(g, 0, 9, '3')
    return g


def well():
    g = A.blank()
    A.rect(g, 0, 12, 14, 14, 'a')
    A.rect(g, 3, 8, 11, 11, 'd')
    A.rect(g, 2, 7, 12, 7, 'e')
    A.rect(g, 3, 4, 3, 7, '2')
    A.rect(g, 11, 4, 11, 7, '2')
    A.tri(g, 2, 4, 12, 1, '6')
    A.rect(g, 7, 5, 7, 6, '2')
    A.rect(g, 6, 6, 8, 7, '3')
    A.put(g, 0, 11, 'a')
    A.put(g, 14, 10, 'a')
    return g


def fountain():
    g = A.blank()
    A.rect(g, 0, 12, 14, 14, 'j')
    A.ellipse(g, 7, 10, 5, 2, '9')
    A.rect(g, 2, 9, 12, 9, 'c')
    A.rect(g, 7, 5, 7, 9, 'c')
    A.put(g, 7, 4, '9')
    A.put(g, 6, 3, '9')
    A.put(g, 8, 3, '9')
    A.put(g, 7, 2, '9')
    A.put(g, 5, 2, '9')
    A.put(g, 9, 2, '9')
    A.put(g, 7, 1, '9')
    A.put(g, 7, 0, '9')
    A.put(g, 0, 11, 'j')
    A.put(g, 14, 11, 'j')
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
