"""Things, 15x15, level 3."""
import art15 as A


def clock():
    g = A.blank()
    A.rect(g, 0, 13, 14, 14, '2')
    A.ellipse(g, 7, 8, 5, 5, '6')
    A.ellipse(g, 7, 8, 4, 4, 'c')
    A.ellipse(g, 3, 1, 2, 2, '6')
    A.ellipse(g, 11, 1, 2, 2, '6')
    A.put(g, 3, 0, '6')
    A.put(g, 11, 0, '6')
    A.line(g, 7, 8, 7, 5, '1')
    A.line(g, 7, 8, 10, 9, '1')
    A.put(g, 7, 8, '1')
    A.put(g, 5, 12, '1')
    A.put(g, 9, 12, '1')
    return g


def key():
    g = A.blank()
    A.rect(g, 0, 13, 14, 14, '2')
    A.ring(g, 7, 3, 3, 3, 'l', w=1.5)
    A.put(g, 7, 0, 'l')
    A.rect(g, 7, 6, 7, 12, 'l')
    A.rect(g, 8, 9, 9, 9, 'l')
    A.rect(g, 8, 11, 9, 11, 'l')
    A.rect(g, 6, 6, 6, 7, 'l')
    A.put(g, 0, 12, '2')
    A.put(g, 14, 12, '2')
    return g


def padlock():
    g = A.blank()
    A.rect(g, 0, 13, 14, 14, '2')
    A.ring(g, 7, 5, 3, 4, 'd', w=1.2)
    A.rect(g, 5, 5, 9, 6, 'd')
    A.rect(g, 3, 7, 11, 12, '7')
    A.put(g, 7, 9, '1')
    A.put(g, 7, 10, '1')
    A.rect(g, 4, 7, 10, 7, 'h')
    A.put(g, 7, 0, 'd')
    A.put(g, 0, 12, '2')
    A.put(g, 14, 11, '2')
    return g


def glass():
    g = A.blank()
    A.rect(g, 0, 13, 14, 14, '2')
    A.rect(g, 4, 0, 10, 1, 'c')
    A.rect(g, 5, 2, 9, 11, 'c')
    A.rect(g, 5, 4, 9, 9, 's')
    A.rect(g, 5, 4, 9, 4, 'k')
    A.ellipse(g, 7, 12, 4, 1, 'c')
    A.put(g, 3, 3, 'c')
    A.put(g, 11, 5, 'c')
    A.put(g, 6, 0, 'd')
    A.put(g, 0, 12, '2')
    A.put(g, 14, 12, '2')
    return g


def teapot():
    g = A.blank()
    A.rect(g, 0, 13, 14, 14, '2')
    A.ellipse(g, 7, 8, 4, 4, 'i')
    A.ellipse(g, 7, 3, 1, 1, 'i')
    A.rect(g, 6, 4, 8, 4, 'i')
    A.line(g, 11, 7, 14, 5, 'i')
    A.put(g, 14, 4, 'i')
    A.ring(g, 2, 8, 2, 2, 'i', w=1.0)
    A.put(g, 0, 8, 'i')
    A.rect(g, 5, 12, 9, 12, 'e')
    A.put(g, 6, 6, 'c')
    A.put(g, 8, 6, 'c')
    return g


def scissors():
    g = A.blank()
    A.rect(g, 0, 13, 14, 14, '2')
    A.line(g, 5, 0, 11, 10, 'd')
    A.line(g, 9, 0, 3, 10, 'd')
    A.put(g, 5, 0, 'd')
    A.put(g, 9, 0, 'd')
    A.ring(g, 3, 12, 1, 1, '6', w=1.0)
    A.ring(g, 11, 12, 1, 1, '6', w=1.0)
    A.put(g, 2, 11, '6')
    A.put(g, 12, 11, '6')
    A.put(g, 0, 9, '2')
    A.put(g, 14, 9, '2')
    return g


def bag():
    g = A.blank()
    A.rect(g, 0, 13, 14, 14, '2')
    A.ring(g, 7, 4, 3, 3, '3', w=1.0)
    A.put(g, 7, 0, '3')
    A.rect(g, 3, 6, 11, 12, '2')
    A.rect(g, 4, 7, 10, 7, '3')
    A.rect(g, 6, 8, 8, 9, 'l')
    A.put(g, 0, 11, '2')
    A.put(g, 14, 10, '2')
    return g


def lamp():
    g = A.blank()
    A.rect(g, 0, 13, 14, 14, '2')
    A.tri(g, 3, 0, 11, 6, '7')
    A.put(g, 7, 0, '7')
    A.rect(g, 7, 7, 7, 11, 'e')
    A.ellipse(g, 7, 12, 3, 1, 'e')
    A.put(g, 4, 6, 'h')
    A.put(g, 10, 6, 'h')
    A.put(g, 0, 12, '2')
    A.put(g, 14, 12, '2')
    return g


FIGS = [
    ('ساعة منبه', 'أشياء', 3, False, clock),
    ('مفتاح', 'أشياء', 3, False, key),
    ('قفل', 'أشياء', 3, False, padlock),
    ('كأس شاي', 'أشياء', 3, False, glass),
    ('إبريق شاي', 'أشياء', 3, False, teapot),
    ('مقص', 'أشياء', 3, False, scissors),
    ('حقيبة', 'أشياء', 3, False, bag),
    ('مصباح', 'أشياء', 3, False, lamp),
]
