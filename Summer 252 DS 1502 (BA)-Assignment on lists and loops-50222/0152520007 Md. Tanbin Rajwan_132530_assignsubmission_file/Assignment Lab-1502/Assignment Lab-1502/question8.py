N=int(input())
if N>1:
    for i in range(2,N):
        if(N%i==0):
            print("Not prime")
            break
        else:
            print("prime")
else:
    print("not prime")
    