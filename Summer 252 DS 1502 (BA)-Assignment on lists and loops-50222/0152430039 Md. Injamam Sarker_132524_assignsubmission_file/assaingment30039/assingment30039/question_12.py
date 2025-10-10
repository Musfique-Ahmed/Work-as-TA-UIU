numbers = list(map(int, input().split()))

max_element = numbers[0]
for num in numbers:
    if num > max_element:
        max_element = num

print(max_element)
