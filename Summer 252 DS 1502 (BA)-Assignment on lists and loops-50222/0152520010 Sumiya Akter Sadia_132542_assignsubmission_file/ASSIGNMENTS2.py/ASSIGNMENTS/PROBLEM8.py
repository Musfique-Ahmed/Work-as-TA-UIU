N=int(input("Enter a number: "))
if N<2:
    print("Not Prime")
else:
    prime=True
    for i in range(2,int(N**0.5)+1):
        if N%i==0:
            prime=False
            break
    print("Prime" if prime else "Not Prime")        