N = int(input("Enter how many numbers: "))
numbers = list(map(float, input("Enter the numbers: ").split()))
total=0
for i in numbers:
    total=total+i
    average=total/N
print(average)
