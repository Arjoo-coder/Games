print("Twin primes less than 1000 are:")

for i in range(3, 1000, 2):   # odd numbers only
    # check if i is prime
    prime1 = True
    for j in range(2, i):
        if i % j == 0:
            prime1 = False
            break

    # check if i+2 is prime
    prime2 = True
    for j in range(2, i+2):
        if (i+2) % j == 0:
            prime2 = False
            break

    if prime1 and prime2:
        print(i, i+2)
