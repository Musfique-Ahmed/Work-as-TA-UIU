import math
a=int(input())
b=int(input())
gcd = math.gcd(a, b)
lcm = (a * b) // gcd
print("GCD:", gcd)
print("LCM:", lcm)
