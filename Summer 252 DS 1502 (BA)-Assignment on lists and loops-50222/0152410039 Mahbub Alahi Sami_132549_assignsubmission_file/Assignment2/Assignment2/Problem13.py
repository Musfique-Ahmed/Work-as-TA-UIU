
nums = list(map(int, input("Enter your numbers:").split()))


if len(nums) == 1:
    print("Cannot do this")
else:
    even_sum = 0
    odd_sum = 0

    for i in range(len(nums)):
        if i % 2 == 0:      
            even_sum += nums[i]
        else:               
            odd_sum += nums[i]

    print("Even index sum:", even_sum)
    print("Odd index sum:", odd_sum)
