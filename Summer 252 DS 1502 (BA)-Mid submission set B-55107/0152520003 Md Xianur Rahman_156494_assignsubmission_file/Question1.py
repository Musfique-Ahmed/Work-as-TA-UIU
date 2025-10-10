sides = list(map(int , input("Enter 3 sides: ").split()))
for s in sides:
    if s<= 0:
        print("Invalid")
        exit()
sides.sort()
a ,b ,c = sides

if a + b <= c:
    print("Not Triangle")
else:
    if sides.count(a) == 3:
        kind = "Equilateral"
    elif sides.count(a) ==2 or sides.count(b) ==2:
        kind = "Isosceles"
    else:
        kind = "Scalene"
if a*a + b*b == c*c:
    print(f"{kind} (right)")
else:
    print("right")