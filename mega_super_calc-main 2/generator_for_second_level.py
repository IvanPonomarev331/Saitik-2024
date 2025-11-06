import random


def get_root():
    numerator = random.randint(-20, 20)
    denominator = 2 ** random.randint(0, 1) * 5 ** random.randint(0, 1)
    return numerator / denominator


def get_task():
    root1 = get_root()
    root2 = get_root()
    k = random.randint(-10, 10)
    while k == 0 or k == 1:
        k = random.randint(-10, 10)
    return [str(k) + " * x<sup>2</sup> " + ('+ ' if k * (-root1 - root2) > 0 else '- ') + \
           str(round(abs(k * (root1 + root2)), 1)) + "x " + (
        "+ " if k * root1 * root2 > 0 else '- ') + str(round(abs(k * root1 * root2), 1)) + " = 0", min(root1, root2)]
