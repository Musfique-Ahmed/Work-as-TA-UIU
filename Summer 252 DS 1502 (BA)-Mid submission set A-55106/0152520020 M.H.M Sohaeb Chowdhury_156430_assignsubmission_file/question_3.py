n = int(input())
new_lst=list(map(int,input().split()))
z = []
for i in new_lst:
    if i not in z:
        z.append(i)
if len(z)<2:
    
   print('NA')
else:
    max_num=z[0]
    min_num=z[0]
    for i in z:
        if min_num<i<max_num:
            max_num=i
    print(max_num)
        