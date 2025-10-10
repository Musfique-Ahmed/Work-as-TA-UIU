n = int(input("Enter a number:"))
if n == 0:
    print("Zero")
if n>0:
    if n % 2 == 0:
        print("positive even")
    else:
        print("negative even")
if n<0:
    if n % 2 != 0:
        print("positive idd")
        print("positive odd")
    else:
        print("Negative odd")