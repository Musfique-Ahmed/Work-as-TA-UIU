x = int(input("Enter the first number (x): "))

y = int(input("Enter the second number (y): "))

if y > x:
    for num in range(x, y + 1):
        print(num ** 2, end=" ")
print("END")