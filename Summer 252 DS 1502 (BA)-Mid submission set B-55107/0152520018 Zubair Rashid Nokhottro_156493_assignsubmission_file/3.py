n=int(input())
arr=list(map(int,input("Enter numbers:").split()))
max_num,max_len=arr[0],1
curr_num,curr_len=arr[0],1

for x in arr[1:]:
    if x==curr_num:
        curr_len+=1
    else:
        curr_num,curr_len=x,1
    if curr_len>max_len:
        max_len,max_num=curr_len,x
print(max_num,max_len)