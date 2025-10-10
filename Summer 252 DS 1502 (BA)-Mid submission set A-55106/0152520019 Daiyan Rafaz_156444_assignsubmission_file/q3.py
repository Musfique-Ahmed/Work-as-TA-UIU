n = int(input())
arr = input().split()


nums = []
for num in arr:
   nums.append(int(num))


unique = []
for num in nums:
  if num not in unique:
    unique.append(num)


if len(unique) < 2:
 print("NA")
# else:

largest = unique[0]
for num in unique:
  if num > largest:
    largest = num


second_largest = None
for num in unique:
  if num != largest:
   if second_largest is None or num > second_largest:
    second_largest = num

print(second_largest)