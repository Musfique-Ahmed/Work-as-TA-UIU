number = int(input("Enter a number to create a right-angled triangle: "))

#"for" loop using for go through to number by iteration
for i in range(number):
    for c in range(i+1):
        print("*", end="")
    print("")     

#Done