lst = list(map(int, input("Enter list elements separated by space: ").split()))

if len(lst) == 1:
    print("Cannot do this")
else:
    even_index_sum = 0
    odd_index_sum = 0
    for i in range(len(lst)):
        if i % 2 == 0:
            even_index_sum += lst[i]
        else:
            odd_index_sum += lst[i]
    print("Sum of even index elements:", even_index_sum)
    print("Sum of odd index elements:", odd_index_sum)