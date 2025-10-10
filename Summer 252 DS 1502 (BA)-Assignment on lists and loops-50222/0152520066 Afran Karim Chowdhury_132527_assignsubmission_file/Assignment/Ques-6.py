import math

a, b = map(int, input().split())

gcd = math.gcd(a, b)
lcm = a * b // gcd

print("GCD:", gcd)
print("LCM:", lcm)
