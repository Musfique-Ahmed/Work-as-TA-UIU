a,b,c = map(int,input().split())
if a <= 0 or b <= 0 or c <=0:
    print('invalid')

elif a+b <= c or a+c <=b or b+c <= a:
    print('not a triangle')
elif a == b == c:
    tri_type = 'equilaterai'
elif a == b or b == c or a == c:
    tri_type = 'isosceles'
else:
    tri_type = 'scalene'
sides = sorted([a,b,c])
if sides[0]**2:
    tri_type += '(right)'
    print(tri_type)