import math

def is_prime(num):
    if num < 2:
        return False
    for i in range(2, int(math.isqrt(num)) +1):
        if num % i ==0:
            return False
        return True
    
def is_perfect_square(num):
    root = int(math.sqrt(num))
    return root * root == num

n = int(input("Enter a number n: "))

prime_powers_dict ={}

for p in range(2, n + 1):
    if is_prime(p):
        powers =[]
        exp = 2
        while True:
            power = p** exp
            if power > 100:
                break
            if not is_perfect_square(power):
                powers.append(power)
            exp += 1
        if powers:
            prime_powers_dict[p] = powers

print("Prime power dictionary:")
print(prime_powers_dict)
