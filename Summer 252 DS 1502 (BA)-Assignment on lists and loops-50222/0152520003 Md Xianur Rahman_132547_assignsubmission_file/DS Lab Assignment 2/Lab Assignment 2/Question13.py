numbers = list(map(int, input().split()))
if len(numbers) == 1:
    print("Cannot do this")
else:
    even_sum = 0 
    odd_sum = 0
    for i in range(len(numbers)):
        if i % 2 == 0:
            even_sum += numbers[i]
        else:
            odd_sum += numbers[i]
print("Even index sum:", even_sum)
print("Odd in index:" , odd_sum)