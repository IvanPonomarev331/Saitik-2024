import random

def get_int():
    val = random.randint(1, 10)
    buffer = [[str(val), str(val)]]
    a = random.randint(1, 5)
    b = random.randint(1, 5)
    c = random.randint(2, 100)
    buffer.append(["log<sub>" + str(c) + "</sub>" + ' (' + str(a ** b) + ')' + " / " + "log<sub>" + str(c) + "</sub>" + ' (' + str(a) + ')', str(b)])
    a = random.randint(1, 5)
    b = random.randint(2, 5)
    buffer.append(["log<sub>" + str(a) + "</sub>" + ' (' + str(a ** b) + ')', str(b)])
    a = random.randint(1, 10)
    b = ["sin(30)", "cos(60)"]
    buffer.append([str(a) + " * " + "2 * " + b[random.randint(0, 1)], str(a)])
    return buffer[random.randint(0, 3)]

def get_block(sz):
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


def get_task():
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
    block = get_block(blocks[0])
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
        block = get_block(i)
        if cnt_block != 1 and i != 0:
            block[0] = '(' + block[0] + ')'
            block[1] = '(' + block[1] + ')'
        normal_res += block[1]
        res += block[0]
    return [res, eval(normal_res)]
