input_list = input("Enter list elements separated by space: ").split()

if len(input_list) == 1:
    print("Cannot do this")
else:
    i = 0
    while i < len(input_list):
        input_list[i] = int(input_list[i])
        i += 1

    even_index_sum = 0
    odd_index_sum = 0

    index = 0
    while index < len(input_list):
        if index % 2 == 0:
            even_index_sum += input_list[index]
        else:
            odd_index_sum += input_list[index]
        index += 1

    print("Even index sum:", even_index_sum)
    print("Odd index sum:", odd_index_sum)
