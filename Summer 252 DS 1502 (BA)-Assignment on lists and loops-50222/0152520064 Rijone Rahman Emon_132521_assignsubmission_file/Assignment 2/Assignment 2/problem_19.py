number = int(input("Enter a number to create a right-angled triangle of square number: "))



#Iterate from 1 to number using a for loop
for i in range(1, number+1):
    for c in range(i):
        print(i**2, end=" ")
    print("")

#Done