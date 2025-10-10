#problem 12
numbers = list(map(int,input("Enter those numbers: ").split()))

maximum = numbers[0]
for i in numbers:
    if i > maximum:
        maximum = i
print(maximum)    
