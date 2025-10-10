a=int(input()) 
b=int(input())

while b!=0:
    r=a%b
    a,b=b,r
    gcd=a
    lcm=(a*b)// gcd
    print("GCD",gcd)
    print("LCM",lcm)

