num= int(input())
numbers = list(map(float, input().split()))
avg = sum(numbers) / num
print("Average:", avg)