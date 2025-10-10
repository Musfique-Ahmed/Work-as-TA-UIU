#problem 8
N = int(input("Enter a number: "))
if N<=1:
    print("Not Prime")
else:
    for i in range (2,int(N**0.5)+1):
        if N %i ==0:
            print("Not Prime")
            break
    else:
        print("Prime")

    