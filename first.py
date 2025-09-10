def fibnumber(n, a, b):
    a = float(a)
    b = float(b)
    if n == 0:
        return a
    elif n == 1:
        return b
    else:
        return fibnumber(n - 1, a, b) + fibnumber(n - 2, a, b)

def fibbystep(a, b, steps):
    a = float(a)
    b = float(b)
    steps = int(steps)
    nums = []
    for i in range(int(steps)):
        nums.append(fibnumber(i, a, b))
    return nums

def fibbylimit(a, b, limit):
    a = float(a)
    b = float(b)
    limit = float(limit)
    nums = []
    i = 0
    while True:
        num = fibnumber(i, a, b)
        if num > limit:
            break
        nums.append(num)
        i += 1
    return nums

def readfile(filename):
    with open(filename, "r") as f:
        line = f.read().strip().split()
        return list(map(float, line))

def step():
    a, b, steps = readfile("text.txt")
    fiblist = fibbystep(a, b, steps)
    writefile("result.txt", fiblist)

def writefile(filename, nums):
    with open(filename, "w") as f:
        for num in nums:
            f.write(str(num) + "\n")

def limit():
    a, b, limit_val = readfile("limit.txt")
    fiblist = fibbylimit(a, b, limit_val)
    writefile("limitresult.txt", fiblist)

step()
limit()
