n = int(input().strip())
for i in range(1, n+1):
    line = ' ' * (n-i) + '*' * i
    print(line)
    