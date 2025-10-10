#problem 9
N = int(input("Enter a number: "))

a,b = 1,1
for i in range(N):
    print(a, end=" ")
    a,b = b, a+b
   