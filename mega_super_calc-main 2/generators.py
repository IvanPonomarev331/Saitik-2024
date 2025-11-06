import random

def get_block1(sz):
    block = ""
    block += str(random.randint(1, 10))
    act = ["*", "-", "+"]
    for i in range(sz):
        block += ' '
        block += act[random.randint(0, 2)]
        block += ' '
        block += str(random.randint(1, 10))
    return block


def get_task1():
    cnt_act = random.randint(3, 5)
    blocks = []
    cnt_block = random.randint(1, cnt_act)
    cnt_act -= cnt_block
    for i in range(cnt_block - 1):
        k = random.randint(0, cnt_act)
        blocks.append(k)
        cnt_act -= k
    blocks.append(cnt_act)
    res = ""
    first_block = get_block1(blocks[0])
    if cnt_block != 1 and blocks[0] != 0:
        first_block = '(' + first_block + ')'
    blocks = blocks[1:]
    res += first_block
    act = ["*", "-", "+"]
    for i in blocks:
        res += ' '
        res += act[random.randint(0, 2)]
        res += ' '
        block = get_block1(i)
        if cnt_block != 1 and i != 0:
            block = '(' + block + ')'
        res += block
    return [res + " = ?", eval(res)]

def get_root():
    numerator = random.randint(-30, 30)
    while numerator == 0:
        numerator = random.randint(-30, 30)
    denominator = 2 ** random.randint(0, 1) * 5 ** random.randint(0, 1)
    return numerator / denominator


def get_task2():
    root1 = get_root()
    root2 = get_root()
    k = random.randint(-10, 10)
    while k == 0 or k == 1:
        k = random.randint(-10, 10)

    return [str(k) + " * x<sup>2</sup> " + ('+ ' if k * (-root1 - root2) > 0 else '- ') + \
           str(round(abs(k * (root1 + root2)), 1)) + "x " + (
        "+ " if k * root1 * root2 > 0 else '- ') + str(round(abs(k * root1 * root2), 1)) + " = 0", min(root1, root2)]




def get_int():
    val = random.randint(1, 10)
    buffer = [[str(val), str(val)]]
    a = random.randint(1, 7)
    b = random.randint(1, 7)
    c = random.randint(2, 100)
    buffer.append(["log<sub>" + str(c) + "</sub>" + ' (' + str(a ** b) + ')' + " / " + "log<sub>" + str(c) + "</sub>" + ' (' + str(a) + ')', str(b)])
    a = random.randint(2, 8)
    b = random.randint(2, 8)
    buffer.append(["log<sub>" + str(a) + "</sub>" + ' (' + str(a ** b) + ')', str(b)])
    a = random.randint(1, 10)
    b = ["sin(30)", "cos(60)"]
    buffer.append([str(a) + " * " + "2 * " + b[random.randint(0, 1)], str(a)])
    return buffer[random.randint(0, 3)]

def get_block3(sz):
    block = ""
    normal_block = ""
    int = get_int()
    block += int[0]
    normal_block += int[1]
    act = ["*", "-", "+"]
    for i in range(sz):
        a = act[random.randint(0, 2)]
        block += ' '
        block += a
        block += ' '
        normal_block += a
        int = get_int()
        block += int[0]
        normal_block += int[1]
    return [block, normal_block]


def get_task3():
    cnt_act = random.randint(3, 5)
    blocks = []
    cnt_block = random.randint(1, cnt_act)
    cnt_act -= cnt_block
    for i in range(cnt_block - 1):
        k = random.randint(0, cnt_act)
        blocks.append(k)
        cnt_act -= k
    blocks.append(cnt_act)
    res = ""
    normal_res = ""
    block = get_block3(blocks[0])
    first_block = block[0]
    normal_first_block = block[1]
    if cnt_block != 1 and blocks[0] != 0:
        first_block = '(' + first_block + ')'
        normal_first_block = '(' + normal_first_block + ')'
    blocks = blocks[1:]
    res += first_block
    normal_res += normal_first_block
    act = ["*", "-", "+"]
    for i in blocks:
        a = act[random.randint(0, 2)]
        res += ' '
        res += a
        res += ' '
        normal_res += a
        block = get_block3(i)
        if cnt_block != 1 and i != 0:
            block[0] = '(' + block[0] + ')'
            block[1] = '(' + block[1] + ')'
        normal_res += block[1]
        res += block[0]
    return [res + " = ?", normal_res]
