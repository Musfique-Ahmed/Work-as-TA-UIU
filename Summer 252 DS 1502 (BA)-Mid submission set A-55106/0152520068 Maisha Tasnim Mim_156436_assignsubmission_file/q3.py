n= int(input())
list = list(map(int,input().split()))
x = []
for i in x:
    if i not in x:
        list.append(i)
        
if len(x)<2:
    print("NA")
    
else:
    max_num = list[0]
    min_num = list[0]
    for i in list:
        if min_num<i<max_num:
            max_num=i
    print(max_num)