nums = list(map(int, input().split()))

max_num = nums[0]

i = 1
while i < len(nums):
    if nums[i] > max_num:
        max_num = nums[i]
    i += 1

print(max_num)
