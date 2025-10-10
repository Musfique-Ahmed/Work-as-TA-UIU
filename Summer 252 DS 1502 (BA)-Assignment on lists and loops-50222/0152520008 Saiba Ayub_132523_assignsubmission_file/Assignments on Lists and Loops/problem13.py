#problem 13
numbers = list(map(int,input("Enter those numbers: ").split()))

if len(numbers)==1:
    print("Cannot do this")
else:
    even_total = 0
    odd_total = 0
    for i in numbers:
        if i % 2 == 0:
            even_total += i
        else:
            odd_total += i
    print("Even index sum: ", even_total) 
    print("Odd index sum: ",odd_total) 
    


