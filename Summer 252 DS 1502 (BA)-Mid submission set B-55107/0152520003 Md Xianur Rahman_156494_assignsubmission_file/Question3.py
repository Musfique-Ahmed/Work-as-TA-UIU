N = int(input())
arr = list(map(int , input().split()))

max_val = arr[0]
max_len = 1

cur_val = arr[0]
cur_len = 1

for i in range(1 ,N):
    if arr[i] == cur_val:
        cur_len += 1
else:
    if cur_len > max_len:
        max_len =cur_len
        max_val = cur_val
    cur_val = arr[i]
    cur_len = 1
if cur_len > max_len:
    max_len = cur_len   
    max_val = cur_val
print(max_val , max_len)
