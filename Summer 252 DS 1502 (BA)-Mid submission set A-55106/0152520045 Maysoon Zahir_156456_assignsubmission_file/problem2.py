n=int(input("n:"))
if n==0:
    print("Zero")
if n>0:
    if n%2==0:
        print("Positive Even")
    else:
        print("Positive Odd")
if n<0:
    if n%2==0:
        print("Negative Even")
    else:
        print("Negative Odd")
    