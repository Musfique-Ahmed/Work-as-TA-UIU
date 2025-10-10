
a, b, c = map(int,input().split())

if a<=0 or b<=0 or c<=0:
    print("INVALID")
elif a + b <= c or a + c<= b or b+c <=a:
    print("NOT triangle")
else:
    if a == b == c:
        kind= "equilateral"
    elif a == b or b==c or a==c:
        kind= "isoscale"
    else :
        kind= "scalen"
        
    sides = sorted ([a, b, c])
    if sides[0]*sides[0]+sides[1]*sides[1]== sides[2]*sides[2]:
        kind+="(right)"
    print(kind)