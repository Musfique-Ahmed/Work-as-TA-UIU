arr = list(map(int, input("Enter list: ").split()))
if len(arr) == 1:
    print("Cannot do this")
else:
    even_sum = sum(arr[i] for i in range(0, len(arr), 2))
    odd_sum = sum(arr[i] for i in range(1, len(arr), 2))
    print("Even index sum:", even_sum)
    print("Odd index sum:", odd_sum)
