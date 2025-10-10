a=int(input())
b=-int(input())
c=int(input())

if a<=0 or b<=0 or c<=0 or a+b<=c or a+c<=b or b+c<=a:
    if a==b==c:
        traingle='equilateral'
    elif a==b or a==c or b==c:
        traingle='isoceles'
    else:
        traingle='scalene'
    
    sides=[a,b,c]
    sides.sort()
    if sides[0]**2+sides[1]**2==sides[2]**2:
        traingle+='(right)'
        print(traingle)
        