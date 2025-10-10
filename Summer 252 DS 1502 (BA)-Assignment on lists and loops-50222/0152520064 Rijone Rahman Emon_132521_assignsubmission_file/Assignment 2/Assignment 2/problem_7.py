number = int(input("Enter a positive integer to find its factorial: "))

factorial = number

#Use if, elif, else to check if input is positive, zero, or negative
if number > 0 :

    #Calculate the product of numbers using a for loop
    for count in range(1, number, 1):
        factorial *= (number - count)
    print(factorial)


elif number == 0:
    print("1")


else:
    print("Factorial is not defined for negative numbers!")


#Done

