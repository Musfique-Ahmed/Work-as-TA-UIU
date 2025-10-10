numbers = list(map(int, input().split()))

if len(numbers) == 1:
    print("Cannot do this")
else:
    sum_odd_index = 0
    sum_even_index = 0
    for i in range(len(numbers)):
        if i % 2 == 0:
            sum_even_index += numbers[i]
        else:
            sum_odd_index += numbers[i]

    print("Sum of even index elements:", sum_even_index)
    print("Sum of odd index elements:", sum_odd_index)
