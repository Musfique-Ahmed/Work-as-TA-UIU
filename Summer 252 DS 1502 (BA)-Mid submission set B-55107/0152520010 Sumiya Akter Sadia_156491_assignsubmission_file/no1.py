a,b,c=list(map(int,input().split()))
if a+b<=c or a+c<=b or b+c<=a:
    print("Not a triangle")
elif a!=b!=c:
    print("Scalene",end="")
elif a==b or b==c or c==a:
    print("Isosceles",end="")
elif a==b==c:
    print("Equalitarel",end="") 
else:
    print("Invalid")     
sides=a,b,c
if a*a+b*b==c*c:
    print("(right)")