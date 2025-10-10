n= list(map(int,input().split()))
sum_of_even= 0
sum_of_odd= 0

if len(n)>=1:
    for i in n:
        if i%2==0:
            sum_of_even= (sum_of_even+i)
        else:
            sum_of_odd= (sum_of_odd+i)
    print("Even index sum:",sum_of_even)
    print("Odd index sum:",sum_of_odd)
elif len(n)<0:
    print("Cannot do this!")