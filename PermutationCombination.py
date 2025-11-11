def factorial(n):
    f = 1
    for i in range(1, n+1):
        f = f * i
    return f

n = int(input("Enter n: "))
r = int(input("Enter r: "))

if r <= n:
    P = factorial(n) // factorial(n-r)       # permutation
    C = P // factorial(r)                    # combination

    print("Permutation P(n,r) =", P)
    print("Combination C(n,r) =", C)
else:
    print("r should be less than or equal to n")
