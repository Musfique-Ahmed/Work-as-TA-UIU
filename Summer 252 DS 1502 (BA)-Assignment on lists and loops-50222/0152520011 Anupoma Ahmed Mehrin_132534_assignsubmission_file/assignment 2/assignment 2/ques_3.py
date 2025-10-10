n = int(input("Enter the length of the binary number: "))

for i in range(1, n + 1):
    if i % 2 == 0:
        print('0', end='')
    else:
        print('1', end='')