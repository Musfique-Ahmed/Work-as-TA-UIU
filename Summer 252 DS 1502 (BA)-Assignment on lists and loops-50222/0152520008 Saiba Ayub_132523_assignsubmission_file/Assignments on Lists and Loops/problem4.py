#problem 4
N = int(input("How many numbers do you want to average? Enter: "))
nums = list(map(float,input("Enter those numbers: ").split()))

total = 0

for i in nums:
    total = total + i
average = total/N
print(average)

    