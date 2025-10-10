input_list = input("Enter list elements separated by space: ").split()

index = 0
while index < len(input_list):
    input_list[index] = int(input_list[index])
    index += 1

max_element = input_list[0]

i = 1
while i < len(input_list):
    if input_list[i] > max_element:
        max_element = input_list[i]
    i += 1

print(max_element)
