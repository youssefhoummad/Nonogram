"""People and objects, batch 2, 15x15, level 3."""
import art15 as A


def doctor():
    g = A.blank()
    A.rect(g, 0, 13, 14, 14, 'a')
    A.ellipse(g, 7, 3, 2, 2, '4')
    A.rect(g, 5, 0, 9, 1, 'c')
    A.put(g, 6, 3, '1')
    A.put(g, 8, 3, '1')
    A.rect(g, 5, 5, 9, 10, 'c')
    A.rect(g, 4, 6, 4, 9, 'c')
    A.rect(g, 10, 6, 10, 8, 'c')
    A.rect(g, 5, 11, 6, 12, '3')
    A.rect(g, 8, 11, 9, 12, '3')
    A.put(g, 7, 6, '6')
    A.put(g, 6, 7, '1')
    A.put(g, 8, 7, '1')
    A.put(g, 7, 8, '1')
    A.put(g, 0, 10, 'a')
    A.put(g, 14, 11, 'a')
    return g


def teacher():
    g = A.blank()
    A.rect(g, 0, 13, 14, 14, 'a')
    A.ellipse(g, 7, 3, 2, 2, '4')
    A.rect(g, 5, 1, 9, 1, '3')
    A.put(g, 7, 0, '3')
    A.put(g, 5, 3, '1')
    A.put(g, 9, 3, '1')
    A.rect(g, 5, 5, 9, 10, '8')
    A.rect(g, 4, 6, 4, 9, '4')
    A.rect(g, 10, 7, 11, 8, '4')
    A.rect(g, 5, 11, 6, 12, '3')
    A.rect(g, 8, 11, 9, 12, '3')
    A.rect(g, 11, 8, 12, 10, '6')
    A.put(g, 0, 12, 'a')
    A.put(g, 14, 6, 'a')
    return g


def player():
    g = A.blank()
    A.rect(g, 0, 13, 14, 14, 'a')
    A.ellipse(g, 7, 3, 2, 2, '4')
    A.rect(g, 5, 1, 9, 1, '6')
    A.put(g, 7, 0, '6')
    A.put(g, 6, 3, '1')
    A.put(g, 8, 3, '1')
    A.rect(g, 5, 5, 9, 9, '7')
    A.rect(g, 4, 6, 4, 8, '4')
    A.rect(g, 10, 6, 10, 8, '4')
    A.rect(g, 5, 10, 6, 12, '3')
    A.rect(g, 8, 10, 9, 12, '3')
    A.ellipse(g, 12, 12, 1, 1, 'c')
    A.put(g, 0, 11, 'a')
    A.put(g, 14, 4, 'a')
    return g


def fisherman():
    g = A.blank()
    A.rect(g, 0, 12, 14, 14, '8')
    A.ellipse(g, 6, 3, 2, 2, '4')
    A.rect(g, 4, 0, 8, 1, 'j')
    A.put(g, 5, 3, '1')
    A.put(g, 7, 3, '1')
    A.rect(g, 4, 5, 8, 10, 'm')
    A.rect(g, 3, 6, 3, 9, '4')
    A.rect(g, 9, 6, 10, 7, '4')
    A.rect(g, 4, 11, 5, 11, '3')
    A.rect(g, 7, 11, 8, 11, '3')
    A.line(g, 10, 7, 13, 0, '2')
    A.line(g, 13, 0, 13, 8, '2')
    A.put(g, 13, 9, '6')
    A.put(g, 0, 13, '8')
    return g


def traveller():
    g = A.blank()
    A.rect(g, 0, 13, 14, 14, '2')
    A.ellipse(g, 6, 3, 2, 2, '4')
    A.rect(g, 4, 1, 8, 1, '3')
    A.put(g, 6, 0, '3')
    A.put(g, 5, 3, '1')
    A.put(g, 7, 3, '1')
    A.rect(g, 4, 5, 8, 10, 'i')
    A.rect(g, 3, 6, 3, 9, '4')
    A.rect(g, 9, 6, 9, 8, '4')
    A.rect(g, 4, 11, 5, 12, '3')
    A.rect(g, 7, 11, 8, 12, '3')
    A.rect(g, 10, 8, 13, 12, '2')
    A.rect(g, 11, 7, 12, 7, '3')
    A.put(g, 0, 11, '2')
    A.put(g, 14, 6, '2')
    return g


def painter():
    g = A.blank()
    A.rect(g, 0, 13, 14, 14, 'a')
    A.ellipse(g, 6, 3, 2, 2, '4')
    A.rect(g, 4, 1, 8, 1, '6')
    A.put(g, 6, 0, '6')
    A.put(g, 5, 3, '1')
    A.put(g, 7, 3, '1')
    A.rect(g, 4, 5, 8, 10, 'k')
    A.rect(g, 3, 6, 3, 9, '4')
    A.rect(g, 9, 6, 10, 7, '4')
    A.rect(g, 4, 11, 5, 12, '3')
    A.rect(g, 7, 11, 8, 12, '3')
    A.ellipse(g, 12, 9, 2, 2, 'j')
    A.put(g, 11, 8, '6')
    A.put(g, 13, 8, '8')
    A.put(g, 12, 10, 'a')
    A.line(g, 10, 7, 12, 4, '3')
    A.put(g, 0, 12, 'a')
    A.put(g, 14, 12, 'a')
    return g


def crate():
    g = A.blank()
    A.rect(g, 0, 13, 14, 14, '2')
    A.rect(g, 3, 5, 11, 12, 'j')
    A.rect(g, 2, 3, 12, 4, 's')
    A.line(g, 3, 7, 11, 7, 's')
    A.line(g, 3, 10, 11, 10, 's')
    A.line(g, 7, 5, 7, 12, 's')
    A.rect(g, 6, 1, 8, 2, 'l')
    A.put(g, 7, 0, 'l')
    A.put(g, 9, 2, 'l')
    A.put(g, 4, 2, '3')
    A.put(g, 0, 11, '2')
    A.put(g, 14, 11, '2')
    return g


def bucket():
    g = A.blank()
    A.rect(g, 0, 13, 14, 14, '2')
    A.rect(g, 2, 0, 12, 0, 'd')
    A.rect(g, 2, 1, 2, 5, 'd')
    A.rect(g, 12, 1, 12, 4, 'd')
    A.rect(g, 3, 6, 11, 12, '8')
    A.put(g, 0, 7, '8')
    A.put(g, 1, 7, '8')
    A.put(g, 2, 7, '8')
    A.rect(g, 3, 6, 11, 6, 'e')
    A.put(g, 5, 9, '9')
    A.put(g, 9, 11, '9')
    A.put(g, 0, 12, '2')
    A.put(g, 14, 12, '2')
    return g


FIGS = [
    ('طبيب', 'أنشطة', 3, False, doctor),
    ('معلم', 'أنشطة', 3, False, teacher),
    ('لاعب كرة', 'أنشطة', 3, False, player),
    ('صياد', 'أنشطة', 3, False, fisherman),
    ('مسافر', 'أنشطة', 3, False, traveller),
    ('رسام', 'أنشطة', 3, False, painter),
    ('صندوق', 'أشياء', 3, False, crate),
    ('سطل', 'أشياء', 3, False, bucket),
]
