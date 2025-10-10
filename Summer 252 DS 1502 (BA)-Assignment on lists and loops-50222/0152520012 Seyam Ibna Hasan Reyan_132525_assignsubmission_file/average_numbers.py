num = int(input())
a = input().split()
sum = 0

for i in range(num):
    sum = sum + float(a[i])

avg = sum / num
print("Average: {:.4f}".format(avg))
