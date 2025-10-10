number = int(input("Enter a number to create a upside-down right-angled triangle: "))

#"for" loop using for go through to number by iteration
for i in range(number):
    for c in range(number-i, 0, -1):
        print("*", end="")
    print("")

#Done