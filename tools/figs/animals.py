"""Animal faces, 15x15. Every figure fills the frame: no empty row or column."""
import art15 as A


def cat():
    g = A.blank()
    A.rect(g, 0, 13, 14, 14, '8')
    A.ellipse(g, 7, 7, 5, 5, 'k')
    A.rect(g, 3, 0, 4, 2, 'k')
    A.put(g, 3, 0, 'k')
    A.rect(g, 10, 1, 11, 3, 'k')
    A.put(g, 4, 1, 'f')
    A.put(g, 10, 2, 'f')
    A.put(g, 5, 6, '1')
    A.put(g, 9, 6, '1')
    A.put(g, 10, 7, '1')
    A.put(g, 11, 7, '1')
    A.put(g, 7, 8, 'f')
    A.put(g, 6, 9, '1')
    A.put(g, 7, 9, '1')
    A.put(g, 8, 9, '1')
    A.line(g, 0, 8, 2, 8, '1')
    A.line(g, 14, 9, 12, 9, '1')
    return g


def dog():
    g = A.blank()
    A.rect(g, 0, 13, 14, 14, '6')
    A.ellipse(g, 7, 7, 5, 5, 's')
    A.rect(g, 2, 2, 3, 8, '2')
    A.rect(g, 11, 0, 12, 3, '2')
    A.put(g, 12, 4, '2')
    A.ellipse(g, 7, 9, 3, 2, 'k')
    A.put(g, 5, 6, '1')
    A.put(g, 9, 6, '1')
    A.put(g, 7, 9, '1')
    A.put(g, 7, 10, '1')
    A.put(g, 8, 11, '6')
    A.put(g, 8, 12, '6')
    return g


def owl():
    g = A.blank()
    A.rect(g, 0, 13, 14, 14, '2')
    A.ellipse(g, 7, 7, 5, 5, '3')
    A.rect(g, 0, 6, 1, 11, '2')
    A.rect(g, 13, 7, 14, 11, '2')
    A.ellipse(g, 7, 6, 4, 3, 'k')
    A.put(g, 4, 0, '3')
    A.put(g, 10, 0, '3')
    A.put(g, 4, 1, '3')
    A.put(g, 10, 1, '3')
    A.ellipse(g, 5, 5, 1, 1, '7')
    A.ellipse(g, 10, 5, 1, 1, '7')
    A.put(g, 5, 5, '1')
    A.put(g, 10, 5, '1')
    A.tri(g, 6, 7, 8, 9, 'h', apex='bottom')
    A.put(g, 5, 12, '7')
    A.put(g, 9, 12, '7')
    return g


def fox():
    g = A.blank()
    A.rect(g, 0, 13, 14, 14, 'b')
    A.rect(g, 3, 4, 11, 8, 'h')
    A.rect(g, 4, 9, 10, 10, 'h')
    A.rect(g, 5, 11, 9, 12, 'h')
    A.rect(g, 3, 0, 4, 3, 'h')
    A.put(g, 3, 0, 'h')
    A.rect(g, 10, 1, 11, 3, 'h')
    A.rect(g, 4, 10, 10, 11, 'c')
    A.rect(g, 6, 12, 8, 12, 'c')
    A.put(g, 7, 12, '1')
    A.put(g, 5, 6, '1')
    A.put(g, 9, 6, '1')
    A.put(g, 10, 6, '1')
    A.put(g, 0, 12, 'b')
    return g


def elephant():
    g = A.blank()
    A.rect(g, 0, 14, 14, 14, 'j')
    A.ellipse(g, 7, 4, 4, 4, 'd')
    A.ellipse(g, 1, 5, 3, 4, 'd')
    A.ellipse(g, 13, 4, 2, 4, 'd')
    A.rect(g, 6, 8, 8, 9, 'd')
    A.rect(g, 6, 10, 8, 10, 'd')
    A.rect(g, 5, 11, 7, 11, 'd')
    A.rect(g, 5, 12, 6, 12, 'd')
    A.put(g, 5, 13, 'd')
    A.put(g, 5, 8, 'c')
    A.put(g, 9, 8, 'c')
    A.put(g, 6, 3, '1')
    A.put(g, 9, 3, '1')
    return g


def lion():
    g = A.blank()
    A.ring(g, 7, 7, 7, 6, 'h', w=3)
    A.rect(g, 0, 3, 0, 6, 'h')      # mane tufts, longer on the left
    A.rect(g, 14, 9, 14, 11, 'h')
    A.put(g, 7, 0, 'h')
    A.put(g, 6, 1, 'h')
    A.put(g, 8, 1, 'h')
    A.ellipse(g, 7, 7, 4, 4, 'k')
    A.put(g, 5, 6, '1')
    A.put(g, 9, 6, '1')
    A.put(g, 10, 7, '1')
    A.put(g, 11, 7, '1')
    A.put(g, 7, 8, '3')
    A.put(g, 6, 9, '1')
    A.put(g, 7, 9, '1')
    A.put(g, 8, 9, '1')
    A.rect(g, 3, 14, 11, 14, 'h')
    return g


def horse():
    g = A.blank()
    A.rect(g, 0, 13, 14, 14, 'a')
    A.rect(g, 4, 2, 5, 9, '3')          # mane
    A.ellipse(g, 7, 6, 3, 4, '2')
    A.rect(g, 6, 9, 8, 11, '3')
    A.rect(g, 5, 12, 9, 12, '3')
    A.tri(g, 5, 0, 6, 3, '2')
    A.tri(g, 9, 0, 10, 3, '2')
    A.put(g, 6, 5, '1')
    A.put(g, 8, 5, '1')
    A.put(g, 7, 10, '1')
    A.put(g, 7, 11, '1')
    A.put(g, 0, 8, 'a')                 # grass tuft reaching the edge
    return g


def rabbit():
    g = A.blank()
    A.rect(g, 0, 13, 14, 14, 'a')
    A.rect(g, 4, 0, 5, 4, 'k')
    A.rect(g, 9, 1, 10, 4, 'k')
    A.ellipse(g, 7, 7, 4, 4, 'k')
    A.rect(g, 4, 1, 4, 3, 'f')
    A.rect(g, 9, 2, 9, 3, 'f')
    A.put(g, 5, 6, '1')
    A.put(g, 9, 6, '1')
    A.put(g, 7, 8, 'f')
    A.put(g, 7, 9, '1')
    A.outline(g)
    A.line(g, 0, 8, 2, 8, '1')
    A.line(g, 14, 7, 12, 7, '1')
    return g


FIGS = [
    ('قطة', 'حيوان', 3, False, cat),
    ('كلب', 'حيوان', 3, False, dog),
    ('بومة', 'حيوان', 3, False, owl),
    ('ثعلب', 'حيوان', 3, False, fox),
    ('فيل', 'حيوان', 3, False, elephant),
    ('أسد', 'حيوان', 3, False, lion),
    ('حصان', 'حيوان', 3, False, horse),
    ('أرنب', 'حيوان', 3, False, rabbit),
]
