#problem 10
N = int(input("Enter an integer number: "))
total = 0

for i in range(1,N+1):
    term = (-1)**(i+1)*i
    total += term
print(total)