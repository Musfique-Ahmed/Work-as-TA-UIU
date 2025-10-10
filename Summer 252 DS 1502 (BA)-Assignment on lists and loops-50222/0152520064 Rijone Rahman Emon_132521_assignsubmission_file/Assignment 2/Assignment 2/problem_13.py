number_list = list(map(int, input("Enter number's for a list: ").split()))

#Check if the length of the list is greater than 1
if len(number_list) > 1:
    even_index_sum = 0
    odd_index_sum = 0

    #"for" loop to calculate sum of even-indexed and odd-indexed numbers
    for i in range(len(number_list)):
        if i%2 == 0:
            even_index_sum += number_list[i]
        elif i%2 == 1:
            odd_index_sum += number_list[i]
    print(f"Even index sum: {even_index_sum}")
    print(f"Odd index sum: {odd_index_sum}")

else:
    print("Cannot do this")

#Done