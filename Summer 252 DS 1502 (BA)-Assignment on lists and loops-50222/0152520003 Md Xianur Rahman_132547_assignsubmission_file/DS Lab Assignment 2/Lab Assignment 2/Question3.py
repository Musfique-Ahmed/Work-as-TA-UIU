N = int(input("Enter a Number:"))
for i in range(1 , N+1):
    if i % 2 != 0:
        print(1 , end=' ')
    else:
        print(0 ,end=' ')