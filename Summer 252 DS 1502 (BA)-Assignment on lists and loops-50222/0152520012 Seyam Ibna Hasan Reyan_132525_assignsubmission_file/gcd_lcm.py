a = int(input())
b = int(input())

# Find GCD
x = a
y = b
while y != 0:
    r = x % y
    x = y
    y = r
gcd = x

# Find LCM
lcm = (a * b) // gcd

print("GCD:", gcd)
print("LCM:", lcm)
