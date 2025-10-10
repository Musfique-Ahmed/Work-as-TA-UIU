N=list(map(int,(input().split())))
even=0
odd=0
if(len(N)>1):
    for i in N:
        if i%2==0:
            even=even+i
        else:
            odd=odd+i
    print(f"sum of even {even}")
    print(f"sum of odd {odd}")
else:
    print("cannot do this")