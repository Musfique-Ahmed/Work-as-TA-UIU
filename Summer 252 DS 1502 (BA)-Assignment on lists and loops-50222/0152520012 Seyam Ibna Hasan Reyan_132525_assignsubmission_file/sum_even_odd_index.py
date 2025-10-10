a = input().split()

if len(a) == 1:
    print("Cannot do this")
else:
    even_sum = 0
    odd_sum = 0
    for i in range(len(a)):
        if i % 2 == 0:
            even_sum = even_sum + int(a[i])
        else:
            odd_sum = odd_sum + int(a[i])
    print("Even index sum:", even_sum)
    print("Odd index sum:", odd_sum)