
def find_gcd(a, b):
    while b:
        a, b = b, a % b
    return a

def find_lcm(a, b):
    return (a * b) // find_gcd(a, b)

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

gcd = find_gcd(a, b)
lcm = find_lcm(a, b)

print("GCD:", gcd)
print("LCM:", lcm)
