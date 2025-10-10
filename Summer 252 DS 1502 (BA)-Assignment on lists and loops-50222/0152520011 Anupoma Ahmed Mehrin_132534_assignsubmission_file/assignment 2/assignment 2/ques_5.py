x = int(input("Enter x: "))
y = int(input("Enter y (should be greater than or equal to x): "))


for i in range(x, y + 1):
    print(i * i, end=" ")

print("END")

