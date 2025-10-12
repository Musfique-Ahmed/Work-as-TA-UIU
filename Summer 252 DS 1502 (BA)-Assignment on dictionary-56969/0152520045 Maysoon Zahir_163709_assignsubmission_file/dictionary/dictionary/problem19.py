n = 30
prime_powers = {}
for p in [2, 3, 5, 7, 11, 13, 17]:
    powers = []
    exp = 2
    while p ** exp <= n:
        powers.append(p ** exp)
        exp += 1
    if powers:
        prime_powers[p] = powers
print(prime_powers)