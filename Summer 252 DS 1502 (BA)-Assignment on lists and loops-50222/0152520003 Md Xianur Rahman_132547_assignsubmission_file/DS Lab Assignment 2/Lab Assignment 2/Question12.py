Numbers = list(map(int , input().split()))
max_num = Numbers[0]

for num in Numbers:
    if num > max_num:
        max_num = num
print(max_num)