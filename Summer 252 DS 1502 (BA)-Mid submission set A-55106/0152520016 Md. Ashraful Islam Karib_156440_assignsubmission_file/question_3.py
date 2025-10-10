n=int(input())
num=list(map(int,(input().split())))
new_list=[]
for i in num:
    if i not in new_list:
        new_list.append(i)
if len(new_list)<2:
    print('NA')
else:
    maximum=new_list[0]
    minimum=new_list[0]
    for i in new_list:
        if minimum<i<maximum:
            maximum=i
    print(maximum)
        
     
    

    