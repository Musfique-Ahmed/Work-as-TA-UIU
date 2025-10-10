n=int(input())
my_list=list(map(int,(input().split())))
distinct=[]
for i in my_list:
    if i not in distinct:
        distinct.append(i)
if len(distinct)<2:
    print("NA")
else:
    maximum=distinct[0]
    minimum=distinct[0]
    for i in distinct:
        if minimum<i<maximum:
            maximum=i
    print(maximum)
        