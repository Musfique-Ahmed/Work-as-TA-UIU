number = int(input("Enter a number to create a diamond: "))



#Iterate from 1 to number using a for loop
for i in range(1, number+1):
    #Use a for loop to print spaces from 0 to i in each iteration
    for a in range(number-i):
        print(" ", end="")


    #Use a for loop to print numbers from i down to 1
    for b in range(i, 0, -1):
        print(b, end="")


    #Use a for loop to print numbers from 2 to i+1
    for c in range(2, i+1, 1):
        print(c, end="")


    #Use a for loop to print spaces from i to number
    for d in range(i, number, 1):
        print(" ", end="")
    print("|")



#Use a for loop to iterate from number down to 1
for j in range(1, number):
    #Use a for loop to print spaces from 0 to j
    for e in range(j):
        print(" ", end="")


    #Use a for loop to print numbers from j down to 0
    for f in range(number-j, 0, -1):
        print(f, end="")


    #Use a for loop to print numbers from 2 up to j
    for g in range(2, number-j+1, 1):
        print(g, end="")


    #Use a for loop to print spaces from 1 to j
    for h in range(1, j+1, 1):
        print(" ", end="")
    print("|")

    #Done