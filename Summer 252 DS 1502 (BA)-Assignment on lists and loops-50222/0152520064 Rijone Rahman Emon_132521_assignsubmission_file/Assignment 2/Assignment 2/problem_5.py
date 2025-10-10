start_number = int(input("Enter the first number to start the series: "))
end_number = int(input("Enter the last number to end the series: "))

#Check if the last number is greater than the first number using an if statement
if start_number < end_number :
    #“Calculate square numbers using a for loop
    for s in range(start_number, end_number+1, 1):
        print(s**2, end=" ")
    print("END")

#Use elif to compare first and last numbers for equality
elif start_number == end_number:
     print("END")

else:
    print("Sorry! Your last number lower then first number.")

#Done
