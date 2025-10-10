n=int(input("Enter your number:"))
if n<0 and n%2==0:
    print("Negetive Even")
elif n<0 and not n%2==0:
    print("Negetive Odd")
elif n>0 and n%2==0:
    print("Positive Even")
elif n>0 and not n%2==0:
    print("Positive Odd")
elif n==0:
    print("Zero")