"""Expert scenes, batch 6: the last ten for the level-4 set."""
import art15 as A


def dam():
    g = A.blank()
    A.rect(g, 0, 9, 14, 10, '8')
    A.rect(g, 0, 13, 14, 14, 'i')
    A.rect(g, 2, 3, 12, 8, 'd')
    A.rect(g, 2, 3, 12, 3, 'e')
    A.rect(g, 4, 6, 5, 8, '8')
    A.rect(g, 9, 6, 10, 8, '8')
    A.put(g, 7, 3, '6')
    A.put(g, 7, 2, '6')
    A.put(g, 7, 1, '6')
    A.put(g, 7, 0, '6')
    A.put(g, 0, 8, '8')
    A.put(g, 14, 7, '8')
    A.put(g, 2, 11, 'i')
    A.put(g, 3, 11, 'i')
    A.put(g, 4, 12, 'i')
    A.put(g, 11, 11, 'i')
    A.put(g, 12, 12, 'i')
    return g


def cave():
    g = A.blank()
    A.rect(g, 0, 13, 14, 14, 'j')
    A.ellipse(g, 7, 9, 7, 6, 'e')
    A.ellipse(g, 7, 10, 3, 4, '1')
    A.ellipse(g, 7, 11, 2, 3, '3')
    A.put(g, 7, 3, 'e')
    A.put(g, 7, 4, 'e')
    A.put(g, 9, 4, 'e')
    A.put(g, 2, 5, 'd')
    A.put(g, 12, 4, 'd')
    A.put(g, 0, 8, 'e')
    A.put(g, 14, 9, 'e')
    A.put(g, 5, 1, 'd')
    A.put(g, 9, 0, 'd')
    A.put(g, 6, 2, 'e')
    A.put(g, 8, 2, 'd')
    return g


def island():
    g = A.blank()
    A.rect(g, 1, 11, 13, 12, '8')
    A.rect(g, 1, 13, 13, 14, 'i')
    A.ellipse(g, 7, 10, 4, 1, 'j')
    A.rect(g, 7, 5, 8, 10, '2')
    A.line(g, 7, 5, 2, 3, 'a')
    A.line(g, 8, 5, 13, 3, 'a')
    A.line(g, 7, 5, 3, 6, 'a')
    A.line(g, 8, 5, 12, 6, 'a')
    A.put(g, 2, 3, 'a')
    A.put(g, 13, 3, 'a')
    A.put(g, 7, 0, 'a')
    A.put(g, 9, 1, 'a')
    A.put(g, 6, 2, 'a')
    A.put(g, 9, 2, 'a')
    A.put(g, 0, 11, '9')
    A.put(g, 14, 11, '9')
    return g


def desert():
    g = A.blank()
    A.rect(g, 0, 11, 14, 14, 'j')
    A.ellipse(g, 11, 1, 2, 2, '7')
    A.rect(g, 4, 7, 5, 11, 's')
    A.ellipse(g, 5, 6, 1, 1, 's')
    A.put(g, 6, 5, 's')
    A.put(g, 4, 4, 's')
    A.rect(g, 2, 8, 4, 9, 's')
    A.put(g, 1, 9, '3')
    A.put(g, 7, 9, 's')
    A.put(g, 7, 10, '3')
    A.put(g, 0, 13, 'j')
    A.put(g, 14, 12, 'j')
    A.put(g, 9, 10, 'j')
    return g


def forest():
    g = A.blank()
    A.rect(g, 0, 13, 14, 14, 'a')
    A.rect(g, 3, 8, 4, 12, '2')
    A.ellipse(g, 3, 5, 3, 3, 'b')
    A.rect(g, 10, 7, 11, 12, '2')
    A.ellipse(g, 10, 4, 3, 3, 'm')
    A.rect(g, 6, 9, 7, 12, '3')
    A.ellipse(g, 7, 7, 2, 2, 'a')
    A.put(g, 3, 1, 'b')
    A.put(g, 10, 0, 'm')
    A.put(g, 7, 4, 'a')
    A.put(g, 0, 10, 'a')
    A.put(g, 14, 10, 'a')
    return g


def field():
    g = A.blank()
    A.rect(g, 0, 13, 14, 14, 'j')
    A.rect(g, 0, 12, 14, 12, 'o')
    A.rect(g, 7, 4, 7, 11, '2')
    A.rect(g, 4, 4, 10, 5, 'm')
    A.rect(g, 5, 6, 9, 7, 'm')
    A.put(g, 5, 4, '1')
    A.put(g, 9, 4, '1')
    A.put(g, 7, 6, '6')
    A.put(g, 6, 8, '6')
    A.put(g, 8, 8, '6')
    A.rect(g, 2, 2, 3, 3, '1')
    A.rect(g, 11, 1, 12, 2, '1')
    A.put(g, 7, 0, '7')
    A.put(g, 7, 1, '7')
    A.put(g, 0, 11, 'j')
    A.put(g, 14, 11, 'j')
    return g


def fountain():
    g = A.blank()
    A.rect(g, 0, 13, 14, 14, 'j')
    A.rect(g, 2, 10, 12, 12, '8')
    A.rect(g, 1, 9, 13, 9, 'e')
    A.rect(g, 7, 5, 7, 9, 'e')
    A.rect(g, 5, 4, 9, 5, 'e')
    A.rect(g, 6, 4, 8, 4, '9')
    A.rect(g, 7, 1, 7, 3, '9')
    A.put(g, 6, 2, '9')
    A.put(g, 8, 2, '9')
    A.put(g, 5, 3, '9')
    A.put(g, 9, 3, '9')
    A.put(g, 4, 6, '9')
    A.put(g, 10, 6, '9')
    A.put(g, 4, 7, '9')
    A.put(g, 10, 7, '9')
    A.put(g, 3, 11, '9')
    A.put(g, 11, 11, '9')
    A.put(g, 7, 0, '9')
    A.rect(g, 4, 11, 10, 11, 'd')
    A.put(g, 0, 12, 'j')
    A.put(g, 14, 12, 'j')
    return g


def tvtower():
    g = A.blank()
    A.rect(g, 0, 13, 14, 14, 'd')
    A.rect(g, 6, 5, 8, 12, 'e')
    A.rect(g, 4, 8, 10, 9, 'e')
    A.rect(g, 5, 10, 9, 10, 'e')
    A.put(g, 7, 0, '6')
    A.put(g, 7, 1, '6')
    A.put(g, 7, 2, 'e')
    A.put(g, 6, 3, 'e')
    A.put(g, 8, 3, 'e')
    A.put(g, 7, 3, 'e')
    A.put(g, 7, 4, 'e')
    A.put(g, 9, 4, 'e')
    A.rect(g, 3, 12, 5, 12, 'e')
    A.rect(g, 9, 12, 11, 12, 'e')
    A.put(g, 0, 12, 'd')
    A.put(g, 14, 12, 'd')
    return g


def station():
    g = A.blank()
    A.rect(g, 0, 13, 14, 14, 'd')
    A.rect(g, 0, 12, 14, 12, 'e')
    A.rect(g, 1, 2, 13, 3, '6')
    A.rect(g, 2, 0, 4, 1, 'c')
    A.rect(g, 9, 0, 11, 1, 'c')
    A.put(g, 1, 4, 'c')
    A.put(g, 13, 5, 'c')
    A.put(g, 0, 6, 'c')
    A.put(g, 14, 7, 'c')
    A.rect(g, 2, 6, 3, 11, 'c')
    A.rect(g, 11, 6, 12, 11, 'c')
    A.rect(g, 5, 7, 9, 11, '8')
    A.rect(g, 6, 8, 8, 9, '9')
    A.put(g, 7, 11, '1')
    A.put(g, 6, 1, '6')
    A.put(g, 8, 1, '6')
    A.put(g, 0, 11, 'd')
    A.put(g, 14, 11, 'd')
    return g


def postoffice():
    g = A.blank()
    A.rect(g, 0, 13, 14, 14, 'j')
    A.rect(g, 2, 4, 12, 10, 'k')
    A.rect(g, 2, 3, 12, 4, '8')
    A.rect(g, 3, 0, 11, 1, '7')
    A.put(g, 7, 0, '3')
    A.put(g, 7, 2, '8')
    A.put(g, 5, 2, '7')
    A.rect(g, 5, 6, 9, 6, '9')
    A.rect(g, 6, 8, 8, 10, '2')
    A.put(g, 4, 8, '6')
    A.put(g, 10, 8, '6')
    A.rect(g, 4, 11, 10, 11, 'd')
    A.put(g, 0, 12, 'j')
    A.put(g, 14, 12, 'j')
    return g


FIGS = [
    ('سد', 'مناظر', 4, True, dam),
    ('كهف', 'مناظر', 4, True, cave),
    ('جزيرة', 'مناظر', 4, True, island),
    ('صحراء', 'مناظر', 4, True, desert),
    ('غابة', 'مناظر', 4, True, forest),
    ('حقل', 'مناظر', 4, True, field),
    ('نافورة كبيرة', 'مناظر', 4, True, fountain),
    ('برج تلفزيون', 'مناظر', 4, True, tvtower),
    ('محطة', 'مناظر', 4, True, station),
    ('مكتب بريد', 'مناظر', 4, True, postoffice),
]
