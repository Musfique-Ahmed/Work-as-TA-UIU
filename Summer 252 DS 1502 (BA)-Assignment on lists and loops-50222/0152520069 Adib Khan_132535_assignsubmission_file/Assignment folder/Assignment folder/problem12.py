lst = list(map(int, input("Enter list elements separated by space: ").split()))
maximum = lst[0]
for num in lst:
    if num > maximum:
        maximum = num
print("Maximum element in the list is:", maximum)