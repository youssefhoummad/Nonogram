"""Animal batch 3: redraws of the weak ones plus new subjects."""
import art15 as A


def bull():
    g = A.blank()
    A.rect(g, 0, 12, 14, 14, 'a')
    A.line(g, 0, 3, 3, 6, 'd')
    A.line(g, 0, 2, 3, 5, 'd')
    A.line(g, 14, 2, 11, 5, 'd')
    A.line(g, 14, 1, 11, 4, 'd')
    A.ellipse(g, 7, 7, 4, 4, '2')
    A.ellipse(g, 2, 8, 1, 1, '2')
    A.ellipse(g, 12, 8, 1, 1, '2')
    A.put(g, 5, 6, '1')
    A.put(g, 9, 6, '1')
    A.ellipse(g, 7, 10, 2, 1, '3')
    A.put(g, 7, 10, '7')
    A.put(g, 6, 11, '7')
    A.put(g, 8, 11, '7')
    return g


def sheep():
    g = A.blank()
    A.rect(g, 0, 13, 14, 14, 'a')
    A.ellipse(g, 7, 6, 5, 6, 'd')
    for (x, y) in [(4, 3), (7, 1), (10, 4), (3, 8), (11, 9), (5, 11), (9, 11), (7, 12)]:
        A.put(g, x, y, 'e')
    A.ellipse(g, 2, 7, 2, 1, 'e')
    A.ellipse(g, 12, 7, 2, 1, 'e')
    A.ellipse(g, 7, 8, 2, 3, 'e')
    A.put(g, 6, 7, 'c')
    A.put(g, 8, 7, 'c')
    A.put(g, 7, 9, '1')
    A.put(g, 0, 10, 'a')
    return g


def camel():
    g = A.blank()
    A.rect(g, 0, 14, 14, 14, 'j')
    A.rect(g, 6, 7, 8, 13, 's')
    A.ellipse(g, 7, 4, 3, 3, 's')
    A.tri(g, 4, 0, 5, 3, 's')
    A.tri(g, 10, 1, 11, 4, 's')
    A.put(g, 4, 0, 's')
    A.put(g, 6, 3, '1')
    A.put(g, 9, 3, '1')
    A.put(g, 7, 6, '3')
    A.put(g, 2, 12, 'j')
    A.put(g, 12, 12, 'j')
    return g


def turtle():
    g = A.blank()
    A.rect(g, 0, 12, 14, 14, 'a')
    A.ellipse(g, 7, 7, 5, 6, 'b')
    for (x, y) in [(5, 5), (7, 3), (9, 6), (6, 9), (8, 10), (10, 5)]:
        A.put(g, x, y, 'a')
    A.ellipse(g, 12, 6, 2, 2, 'a')
    A.put(g, 13, 5, '1')
    A.rect(g, 2, 12, 3, 13, 'a')
    A.rect(g, 11, 12, 12, 13, 'a')
    A.put(g, 0, 10, 'a')
    A.put(g, 7, 0, 'a')
    A.put(g, 6, 1, 'b')
    return g


def donkey():
    g = A.blank()
    A.rect(g, 0, 13, 14, 14, 'a')
    A.rect(g, 4, 0, 4, 5, 'd')
    A.rect(g, 10, 1, 10, 6, 'd')
    A.put(g, 4, 0, 'd')
    A.put(g, 10, 1, 'd')
    A.ellipse(g, 7, 8, 3, 3, 'd')
    A.ellipse(g, 7, 10, 2, 1, 'k')
    A.put(g, 6, 7, '1')
    A.put(g, 9, 7, '1')
    A.put(g, 7, 10, '1')
    A.put(g, 7, 11, '1')
    A.line(g, 0, 9, 3, 9, 'd')
    A.put(g, 14, 12, 'a')
    return g


def monkey():
    g = A.blank()
    A.rect(g, 0, 13, 14, 14, 'a')
    A.ellipse(g, 1, 7, 2, 3, '2')
    A.ellipse(g, 13, 6, 1, 2, '2')
    A.ellipse(g, 7, 7, 5, 5, '2')
    A.ellipse(g, 7, 8, 3, 3, '4')
    A.ellipse(g, 7, 10, 2, 1, 'k')
    A.put(g, 5, 6, '1')
    A.put(g, 9, 6, '1')
    A.put(g, 7, 8, '3')
    A.put(g, 7, 10, '1')
    A.put(g, 6, 0, '2')
    A.put(g, 8, 1, '2')
    return g


def rooster():
    g = A.blank()
    A.rect(g, 0, 13, 14, 14, 'a')
    A.put(g, 5, 0, '6')
    A.put(g, 6, 0, '6')
    A.put(g, 7, 0, '6')
    A.put(g, 8, 1, '6')
    A.put(g, 5, 1, '6')
    A.rect(g, 0, 6, 2, 9, 'b')
    A.put(g, 0, 5, 'b')
    A.put(g, 1, 10, 'b')
    A.ellipse(g, 7, 5, 3, 3, '6')
    A.put(g, 6, 4, '1')
    A.rect(g, 10, 5, 11, 5, '7')
    A.put(g, 11, 6, '7')
    A.put(g, 7, 9, '6')
    A.ellipse(g, 7, 11, 4, 2, '6')
    A.put(g, 14, 8, 'b')
    return g


def fish():
    g = A.blank()
    A.rect(g, 0, 11, 14, 14, '8')
    A.tri(g, 0, 3, 3, 11, 'h')
    A.ellipse(g, 8, 7, 4, 3, 'h')
    A.rect(g, 7, 3, 9, 3, 'h')
    A.put(g, 10, 6, '1')
    A.put(g, 12, 9, '9')
    A.put(g, 13, 8, '9')
    A.put(g, 13, 11, '9')
    A.put(g, 7, 10, '6')
    A.put(g, 14, 13, '9')
    A.put(g, 12, 2, '9')
    A.put(g, 13, 1, '9')
    A.put(g, 12, 0, '9')
    A.put(g, 9, 1, '9')
    return g


FIGS = [
    ('ثور', 'حيوان', 3, False, bull),
    ('خروف', 'حيوان', 3, False, sheep),
    ('جمل', 'حيوان', 3, False, camel),
    ('سلحفاة', 'حيوان', 3, False, turtle),
    ('حمار', 'حيوان', 3, False, donkey),
    ('قرد صغير', 'حيوان', 3, False, monkey),
    ('ديك', 'حيوان', 3, False, rooster),
    ('سمكة', 'حيوان', 3, False, fish),
]
