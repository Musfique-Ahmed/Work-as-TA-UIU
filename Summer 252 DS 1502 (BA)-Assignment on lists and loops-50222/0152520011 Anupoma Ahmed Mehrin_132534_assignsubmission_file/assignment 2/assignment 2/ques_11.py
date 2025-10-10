num = input("Enter a number: ")

index = len(num) - 1

reversed_num = ""

while index >= 0:
    reversed_num += num[index]
    index -= 1

print(reversed_num)
