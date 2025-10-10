n = int(input("Enter N: "))

binary = ""

for i in range(n):
    binary += "10"[i % 2]
print(binary)
