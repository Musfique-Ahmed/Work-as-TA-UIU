#problem 6
x = int(input("Enter first number: "))
y = int(input("Enter second number: "))

a,b = x,y
while b != 0:
    a,b = b, a%b
gcd = a
lcm = (x*y)//gcd
print("GCD: ",gcd)
print("LCM: ",lcm)