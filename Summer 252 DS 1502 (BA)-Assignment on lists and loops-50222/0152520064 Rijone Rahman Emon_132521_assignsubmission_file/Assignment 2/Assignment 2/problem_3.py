#Take number from user
lenth = int(input("Enter the lenth for the binary number: "))

#"for" loop using for iteration
for b in range(lenth):

    #Check if the number of iterations is even
    if b%2 == 0:
        #Output binary 1
        print("1", end="")

    #Check if the number of iterations is odd
    elif b%2 == 1:
        #Output binary 0
        print("0", end="") 

#Done