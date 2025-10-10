numbers = list(map(int, input().split()))

if len(numbers) == 1:
    print("Cannotdothis")
else:
    even_sum = 0
    odd_sum = 0

    for i in range(len(numbers)):
        if i % 2 == 0:
            even_sum += numbers[i]
        else:
            odd_sum += numbers[i]

    print("Evenindexsum:", even_sum)
    print("Oddindexsum:", odd_sum)
