a = input().split()
max_num = int(a[0])

for i in a:
    if int(i) > max_num:
        max_num = int(i)

print(max_num)
