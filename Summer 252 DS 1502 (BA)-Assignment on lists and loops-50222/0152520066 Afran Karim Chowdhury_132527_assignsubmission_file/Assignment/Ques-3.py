length = int(input("Enter the length of binary number: "))
i = 0
while i < length:
    if i % 2 == 0:
        print("1", end="")
    else:
        print("0", end="")
    i += 1
