for n in range(10, 1001):
    s = 0
    for d in str(n):
        s += int(d) * int(d) * int(d)
    if s == n:
        print(n, " is Armstrong")
    else:
        print(n, " is Not Armstrong")
        