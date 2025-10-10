x=int(input())
y=int(input())
if y >x:
    for i in range(x, y+1):
        print( i * i, end=" ")
else:
    print("invalid input:y must be greater than x")

print("END")