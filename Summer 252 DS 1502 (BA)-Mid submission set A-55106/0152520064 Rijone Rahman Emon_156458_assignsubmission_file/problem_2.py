number = int(input("Enter a number: "))

if -10**6 <= number <= 10**6:
    if number == 0:
        print("Zero")
    elif number > 0:
        print("Positive", end=" ")
        if number % 2 == 0:
            print("Even")
        else:
            print("Odd")
    elif number < 0:
        print("Nagetive", end=" ")
        if number % 2 == 0:
            print("Even")
        else:
            print("Odd")
else:
    print("Enter a number between -10**6 to 10**6: ")

