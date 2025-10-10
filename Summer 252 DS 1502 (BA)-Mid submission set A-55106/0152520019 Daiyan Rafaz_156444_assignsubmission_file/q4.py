n=int(input("Enter your number:"))
for i in range(1,n+1):

    print (*[i*j for j in range(1,n+1)])