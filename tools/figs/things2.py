"""Things, batch 2, 15x15, level 3."""
import art15 as A


def books():
    g = A.blank()
    A.rect(g, 0, 13, 14, 14, '2')
    A.rect(g, 2, 9, 12, 12, '6')
    A.rect(g, 3, 10, 11, 11, 'c')
    A.rect(g, 2, 9, 3, 12, '3')
    A.rect(g, 3, 6, 11, 8, '8')
    A.rect(g, 3, 6, 4, 8, '1')
    A.rect(g, 4, 3, 10, 5, 'a')
    A.rect(g, 9, 0, 9, 3, '7')
    A.put(g, 9, 0, '7')
    return g


def hat():
    g = A.blank()
    A.rect(g, 0, 13, 14, 14, '2')
    A.rect(g, 1, 9, 13, 10, '3')
    A.rect(g, 4, 4, 10, 8, '3')
    A.rect(g, 4, 7, 10, 8, '6')
    A.line(g, 11, 0, 12, 5, '7')
    A.put(g, 11, 0, '7')
    A.put(g, 0, 11, '2')
    A.put(g, 14, 11, '2')
    A.put(g, 7, 11, '3')
    A.put(g, 7, 12, '3')
    return g


def boot():
    g = A.blank()
    A.rect(g, 0, 13, 14, 14, '2')
    A.rect(g, 4, 1, 8, 9, '2')
    A.rect(g, 4, 10, 12, 11, '2')
    A.rect(g, 3, 12, 13, 12, '3')
    A.rect(g, 5, 3, 7, 3, 'c')
    A.rect(g, 5, 5, 7, 5, 'c')
    A.rect(g, 5, 7, 7, 7, 'c')
    A.put(g, 4, 0, '2')
    A.put(g, 8, 0, '2')
    A.put(g, 0, 11, '2')
    A.put(g, 14, 10, '2')
    return g


def phone():
    g = A.blank()
    A.rect(g, 0, 13, 14, 14, '2')
    A.rect(g, 4, 1, 10, 12, '1')
    A.rect(g, 5, 2, 9, 10, '9')
    A.rect(g, 5, 1, 8, 1, 'e')
    A.put(g, 6, 11, 'e')
    A.put(g, 7, 0, '1')
    A.put(g, 6, 6, 'c')
    A.put(g, 7, 6, 'c')
    A.put(g, 11, 4, '1')
    A.put(g, 11, 5, '1')
    A.put(g, 0, 12, '2')
    A.put(g, 14, 12, '2')
    return g


def camera():
    g = A.blank()
    A.rect(g, 0, 13, 14, 14, '2')
    A.rect(g, 2, 5, 12, 11, '1')
    A.ellipse(g, 7, 8, 3, 3, 'd')
    A.ellipse(g, 7, 8, 1, 1, '9')
    A.rect(g, 3, 6, 5, 7, 'c')
    A.line(g, 2, 4, 4, 1, '3')
    A.line(g, 12, 4, 10, 1, '3')
    A.put(g, 4, 0, '3')
    A.put(g, 10, 0, '3')
    A.put(g, 0, 11, '2')
    A.put(g, 14, 11, '2')
    A.put(g, 6, 12, '3')
    A.put(g, 8, 12, '3')
    return g


def basket():
    g = A.blank()
    A.rect(g, 0, 13, 14, 14, '2')
    A.ring(g, 7, 5, 5, 5, 'l', w=1.2)
    A.rect(g, 2, 8, 12, 12, 'j')
    A.line(g, 3, 10, 11, 10, 'l')
    A.line(g, 3, 11, 11, 11, 'l')
    A.put(g, 7, 0, 'l')
    A.put(g, 5, 7, '6')
    A.put(g, 8, 6, 'a')
    A.put(g, 9, 7, '6')
    A.put(g, 7, 4, 'l')
    A.put(g, 0, 12, '2')
    A.put(g, 14, 12, '2')
    return g


def jug():
    g = A.blank()
    A.rect(g, 0, 13, 14, 14, '2')
    A.ellipse(g, 7, 8, 4, 4, 's')
    A.rect(g, 5, 1, 9, 4, 's')
    A.rect(g, 4, 0, 10, 0, '3')
    A.ring(g, 11, 7, 2, 3, 's', w=1.0)
    A.put(g, 4, 6, '6')
    A.put(g, 9, 9, '6')
    A.put(g, 6, 10, '6')
    A.put(g, 0, 12, '2')
    A.put(g, 14, 12, '2')
    return g


def hammer():
    g = A.blank()
    A.rect(g, 0, 13, 14, 14, '2')
    A.rect(g, 1, 1, 6, 3, 'e')
    A.line(g, 6, 3, 12, 12, '2')
    A.put(g, 0, 0, 'e')
    A.put(g, 12, 12, '2')
    A.put(g, 14, 11, '2')
    A.put(g, 7, 6, '3')
    A.put(g, 0, 11, '2')
    return g


def chair():
    g = A.blank()
    A.rect(g, 0, 13, 14, 14, '2')
    A.rect(g, 4, 1, 9, 7, '2')
    A.rect(g, 3, 8, 11, 9, '3')
    A.rect(g, 4, 10, 4, 12, '3')
    A.rect(g, 10, 10, 10, 12, '3')
    A.put(g, 7, 0, '2')
    A.put(g, 6, 3, '3')
    A.put(g, 8, 5, '3')
    A.put(g, 0, 12, '2')
    A.put(g, 14, 12, '2')
    return g


FIGS = [
    ('كتاب', 'أشياء', 3, False, books),
    ('قبعة', 'أشياء', 3, False, hat),
    ('حذاء', 'أشياء', 3, False, boot),
    ('هاتف', 'أشياء', 3, False, phone),
    ('كاميرا', 'أشياء', 3, False, camera),
    ('سلة', 'أشياء', 3, False, basket),
    ('جرة', 'أشياء', 3, False, jug),
    ('مطرقة', 'أشياء', 3, False, hammer),
    ('كرسي', 'أشياء', 3, False, chair),
]
