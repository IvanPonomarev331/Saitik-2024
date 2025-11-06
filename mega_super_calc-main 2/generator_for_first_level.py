import random


def get_block(sz):
    block = ""
    block += str(random.randint(1, 10))
    act = ["*", "-", "+"]
    for i in range(sz):
        block += ' '
        block += act[random.randint(0, 2)]
        block += ' '
        block += str(random.randint(1, 10))
    return block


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
    first_block = get_block(blocks[0])
    if cnt_block != 1 and blocks[0] != 0:
        first_block = '(' + first_block + ')'
    blocks = blocks[1:]
    res += first_block
    act = ["*", "-", "+"]
    for i in blocks:
        res += ' '
        res += act[random.randint(0, 2)]
        res += ' '
        block = get_block(i)
        if cnt_block != 1 and i != 0:
            block = '(' + block + ')'
        res += block
    return [res, eval(res)]
