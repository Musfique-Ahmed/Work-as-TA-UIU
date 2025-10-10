number = int(input("Enter a natural number to check if it is prime or not: "))


#Check if the user input is a natural number starting from 2
if number > 1:
    #Check if the user input is equal to 2
    if number == 2:
        prime = "Prime"
    else:
        #Use a for loop to calculate divisors of the user input from 2 down to 1
        for d in range(2, number, 1):
            if number%d == 0:
                prime = "Not Prime"
                break
            elif number%d != 0:
                prime = "Prime"


#Check if the user input is the natural number 1
elif number == 1:
    prime = "Not Prime"

#Check if the user input is not a natural number
else:
    prime = "Your number is not a natural number."
print(prime)

#Done