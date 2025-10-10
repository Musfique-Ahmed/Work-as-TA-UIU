N=list(map(int,(input().split())))
if N[0]<N[1]:
    for i in range(N[0],N[1]+1,1):
        print(i*i,end=" ")
else:
    print ("end")
