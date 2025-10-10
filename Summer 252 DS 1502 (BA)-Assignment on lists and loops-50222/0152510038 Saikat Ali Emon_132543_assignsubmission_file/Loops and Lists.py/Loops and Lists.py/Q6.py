import math
a=int(input())
b=int(input())
gcd=math.gcd(a,b)
lcm=(a*b)//gcd
print("gcd:",gcd)
print("lcm:",lcm)