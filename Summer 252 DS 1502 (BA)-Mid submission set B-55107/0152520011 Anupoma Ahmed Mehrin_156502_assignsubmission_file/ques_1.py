a=int(input())
b=int(input())
c=int(input())
if a+b<=c and a+c<=b and b+c<=a:
    if a==b==c:
        print("Equilateral",end=" ")
    elif a==b or b==c or a==c: 
        print("Isosceles",end=" ")  
    else:
        print("Isosceles",end=" ") 
        
        
    if a+b<=c and (a**2+b**2)==c**2 or a+c<=b and (a**2+c**2)==b**2 or b+c<=a:
        print("(right)")
else:
    print("Not a triangle")        
        