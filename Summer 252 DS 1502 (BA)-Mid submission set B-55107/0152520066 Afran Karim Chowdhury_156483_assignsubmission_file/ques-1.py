a=int(input("enter the side: "))
b=int(input("enter the side: "))
c=int(input("enter the side: "))
if (a<=0 or b<=0 or c<=0):
    print("Invalid side")
elif(a+b<=c or a+c<=b or b+c<=a):
    print("Not a Triangle")
elif(a==b or b==c or a==c):
    print("Isosceles")     
elif(a== b ==c):
    print("equilateral")
for i in range(1):
    if (a<=0 or b<=0 or c<=0):
        print("Invalid side")
    elif(a+b<=c or a+c<=b or b+c<=a):
        print("Not a Triangle")
 
    elif((a**2+b**2 == c**2 or a**2+c**2 == b**2 or b**2+c**2 == a**2 and a!=b!=c )):
        triangle = "scalene" + "(right)"
        print(triangle)
            
    

