N = int(input("Enter the length of the binary number: "))

binary = ""
for i in range(N):
    if i % 2 == 0:
        binary += "1"
    else:
        binary += "0"

print(binary)

