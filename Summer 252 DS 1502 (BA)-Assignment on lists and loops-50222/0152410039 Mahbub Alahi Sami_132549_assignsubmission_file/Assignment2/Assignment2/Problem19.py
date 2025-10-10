n= int(input("Enter number of rows: "))
for i in range(1, n + 1):
    row_value = i * i 
    for j in range(i):  
        print(row_value, end=" ")
    print()
