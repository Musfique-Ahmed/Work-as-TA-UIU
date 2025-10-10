N= int(input("Enter the input: "))
a= "*"
for i in range(N):
    for j in range(N - i):
        print(a, end='') 
    print()  