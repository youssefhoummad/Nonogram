"""Animal faces, batch 2, 15x15."""
import art15 as A


def tiger():
    g = A.blank()
    A.rect(g, 0, 13, 14, 14, 'a')
    A.ellipse(g, 7, 7, 5, 5, 'h')
    A.rect(g, 3, 0, 4, 3, 'h')
    A.put(g, 3, 0, 'h')
    A.rect(g, 10, 1, 11, 3, 'h')
    A.rect(g, 7, 2, 7, 4, '1')
    A.rect(g, 4, 4, 4, 6, '1')
    A.rect(g, 11, 5, 11, 6, '1')
    A.ellipse(g, 7, 9, 3, 2, 'c')
    A.put(g, 5, 6, '1')
    A.put(g, 9, 6, '1')
    A.put(g, 7, 8, '1')
    A.put(g, 6, 10, '1')
    A.put(g, 8, 10, '1')
    A.line(g, 0, 7, 2, 7, '1')
    A.line(g, 14, 8, 12, 8, '1')
    return g


def bear():
    g = A.blank()
    A.rect(g, 0, 13, 14, 14, '8')
    A.ellipse(g, 3, 2, 2, 2, '2')
    A.ellipse(g, 11, 2, 2, 2, '2')
    A.ellipse(g, 7, 7, 5, 5, '2')
    A.ellipse(g, 7, 9, 3, 2, 'k')
    A.put(g, 5, 6, '1')
    A.put(g, 9, 6, '1')
    A.put(g, 7, 9, '1')
    A.put(g, 7, 10, '1')
    A.put(g, 0, 12, '8')
    return g


def frog():
    g = A.blank()
    A.rect(g, 0, 13, 14, 14, '9')
    A.ellipse(g, 7, 8, 5, 4, 'a')
    A.ellipse(g, 4, 2, 2, 2, 'a')
    A.ellipse(g, 10, 3, 2, 2, 'a')
    A.put(g, 4, 2, 'c')
    A.put(g, 4, 1, '1')
    A.put(g, 10, 3, 'c')
    A.put(g, 10, 2, '1')
    A.line(g, 4, 9, 10, 9, '1')
    A.put(g, 7, 10, '6')
    A.put(g, 0, 11, 'a')
    A.put(g, 14, 10, 'a')
    return g


def monkey():
    g = A.blank()
    A.rect(g, 0, 13, 14, 14, 'a')
    A.ellipse(g, 2, 6, 2, 3, '2')
    A.ellipse(g, 12, 8, 2, 2, '2')
    A.ellipse(g, 7, 7, 5, 5, '2')
    A.put(g, 6, 0, '2')
    A.put(g, 8, 0, '2')
    A.put(g, 7, 1, '2')
    A.ellipse(g, 7, 8, 3, 3, '4')
    A.put(g, 5, 6, '1')
    A.put(g, 9, 6, '1')
    A.put(g, 7, 8, '3')
    A.put(g, 6, 10, '1')
    A.put(g, 7, 10, '1')
    A.put(g, 8, 10, '1')
    return g


def mouse():
    g = A.blank()
    A.rect(g, 0, 13, 14, 14, 'a')
    A.ellipse(g, 3, 4, 3, 3, 'd')
    A.ellipse(g, 11, 3, 3, 3, 'd')
    A.ellipse(g, 3, 4, 1, 1, 'f')
    A.ellipse(g, 11, 3, 1, 1, 'f')
    A.ellipse(g, 7, 8, 4, 4, 'd')
    A.put(g, 5, 7, '1')
    A.put(g, 9, 7, '1')
    A.put(g, 7, 10, 'f')
    A.line(g, 0, 9, 3, 9, '1')
    A.line(g, 14, 10, 11, 10, '1')
    A.put(g, 3, 1, 'd')
    A.put(g, 11, 0, 'd')
    return g


def rooster():
    g = A.blank()
    A.rect(g, 0, 13, 14, 14, 'a')
    A.put(g, 5, 0, '6')
    A.put(g, 6, 0, '6')
    A.put(g, 7, 0, '6')
    A.put(g, 5, 1, '6')
    A.put(g, 7, 1, '6')
    A.put(g, 8, 1, '6')
    A.ellipse(g, 7, 6, 4, 4, '6')
    A.put(g, 5, 5, 'c')
    A.put(g, 5, 5, '1')
    A.put(g, 9, 5, 'c')
    A.put(g, 9, 5, '1')
    A.tri(g, 6, 7, 8, 9, '7', apex='bottom')
    A.put(g, 7, 10, '6')
    A.put(g, 7, 11, '6')
    A.put(g, 2, 10, '6')
    A.put(g, 12, 9, '6')
    return g


def rooster_placeholder():
    return rooster()


def penguin():
    g = A.blank()
    A.rect(g, 0, 14, 14, 14, '9')
    A.ellipse(g, 7, 7, 4, 6, '1')
    A.ellipse(g, 7, 9, 2, 3, 'c')
    A.put(g, 5, 5, 'c')
    A.put(g, 9, 5, 'c')
    A.put(g, 5, 5, '1')
    A.put(g, 9, 5, '1')
    A.tri(g, 6, 7, 8, 8, 'h', apex='bottom')
    A.put(g, 4, 13, 'h')
    A.put(g, 10, 13, 'h')
    A.put(g, 2, 8, '1')
    A.put(g, 12, 6, '1')
    A.put(g, 12, 7, '1')
    A.put(g, 7, 0, '1')
    A.put(g, 8, 1, '1')
    return g


def giraffe():
    g = A.blank()
    A.rect(g, 0, 14, 14, 14, 'a')
    A.rect(g, 6, 6, 8, 14, '7')
    for (x, y) in [(6, 8), (8, 9), (7, 11), (6, 12), (8, 13)]:
        A.put(g, x, y, 'h')
    A.ellipse(g, 7, 4, 3, 3, '7')
    A.rect(g, 4, 0, 4, 2, '7')
    A.rect(g, 10, 0, 10, 2, '7')
    A.put(g, 3, 0, '7')
    A.put(g, 11, 0, '7')
    A.ellipse(g, 2, 4, 1, 1, '7')
    A.ellipse(g, 12, 3, 1, 1, '7')
    A.put(g, 6, 4, '1')
    A.put(g, 9, 4, '1')
    A.put(g, 7, 6, '3')
    A.put(g, 0, 12, 'a')
    return g


FIGS = [
    ('نمر', 'حيوان', 3, False, tiger),
    ('دب', 'حيوان', 3, False, bear),
    ('ضفدع', 'حيوان', 3, False, frog),
    ('قرد', 'حيوان', 3, False, monkey),
    ('فأر', 'حيوان', 3, False, mouse),
    ('ديك', 'حيوان', 3, False, rooster),
    ('بطريق', 'حيوان', 3, False, penguin),
    ('زرافة', 'حيوان', 3, False, giraffe),
]
