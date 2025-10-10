n = int(input("Enter an integer number: "))
if n <= 0:
    if n < 0:
        print("Negative", end = " ")
        if n %2 == 0:
            print("Even")
        else:
            print("Odd")
    else:
        print("Zero")
else:
    print ("Positive", end=" ")
    if n%2 == 0:
        print("Even")
    else:
        print("Odd")

