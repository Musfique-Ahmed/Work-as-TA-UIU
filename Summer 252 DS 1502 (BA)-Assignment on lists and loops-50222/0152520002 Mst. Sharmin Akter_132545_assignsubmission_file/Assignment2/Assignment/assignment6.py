import math
a=int(input())
b=int(input())
gcd = math.gcd(a,b)
lmc = (a * b) // gcd
print("GCD:", gcd)
print("LMC:",lmc)