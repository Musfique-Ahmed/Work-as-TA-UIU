number = int(input("Enter a number to create an identity matrix: "))

#Iterate through numbers using a for loop
for a in range(1, number+1, 1):
    for b in range(1, number+1, 1):

        #Check diagonal elements where row and column indices are equal
        if a == b:
            print("1", end=" ")
        else:
            print("0", end=" ")
    print("")

#Done
