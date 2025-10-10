N = int(input("Enter the number:"))
if N==0:
    print("Zero")
if N>0:
    print("positive")
    if N%2==0:
        print("Positive Even")
    else:
        print("Positive Odd")
else:
    print("Negative")
    if N%2==0:
        print("Negative Even")
    else:
        print("Negative Odd")