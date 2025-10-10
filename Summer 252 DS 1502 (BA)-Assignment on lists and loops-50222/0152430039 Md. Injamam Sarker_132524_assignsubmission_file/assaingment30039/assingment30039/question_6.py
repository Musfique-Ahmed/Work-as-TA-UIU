a, b = map(int, input().split())

x = a
y = b

while y != 0:
    temp = y
    y = x % y
    x = temp

gcd = x

lcm = (a * b) // gcd

print("GCD:", gcd)
print("LCM:", lcm)
