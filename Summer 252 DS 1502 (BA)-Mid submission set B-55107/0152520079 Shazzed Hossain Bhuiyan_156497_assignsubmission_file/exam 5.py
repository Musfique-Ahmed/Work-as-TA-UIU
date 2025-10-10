n = int(input().strip())
arr = list(map(int,input().split()))
best_val = arr[0]
best_len = 1 
curr_val = arr[0]
curr_len = 1
for x in arr[1:]:
    if x == curr_val:
        curr_len += 1
    else:
        if curr_len >best_len:
            best_len = curr_len
            best_val = curr_len
        curr_val = x
        curr_len = 1
    if curr_len > best_len:
        best_len = curr_len
        best_val = curr_val
print(best_val,best_len)