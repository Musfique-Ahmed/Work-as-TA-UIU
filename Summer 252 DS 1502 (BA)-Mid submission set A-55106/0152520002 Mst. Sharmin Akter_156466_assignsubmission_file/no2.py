n=int(input())
if n<=0:
    if n<0:
        print("negetive",end=" ")
        if n %2==0:
            print("even")
        else:
            print("odd")
    else:
        print("zero")
else:
    print("positive",end=" ")
    if n %2==0:
        print("even")
    else:
        print("odd")
