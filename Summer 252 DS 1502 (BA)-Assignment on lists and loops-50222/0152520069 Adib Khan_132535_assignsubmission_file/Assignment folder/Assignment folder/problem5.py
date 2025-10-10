x = int(input("Enter the value of x: "))
y = int(input("Enter the value of y (y > x): "))

if y > x:
    for i in range(x, y + 1):
        print(i ** 2, end=" ")
    print("\nEND")
else:
    print("Error: y must be greater than x.")