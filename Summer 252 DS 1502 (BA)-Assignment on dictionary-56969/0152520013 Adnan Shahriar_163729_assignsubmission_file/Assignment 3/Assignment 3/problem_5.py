my_List = [ 
    {"a": 10, "b": 20}, 
    {"a": 30, "b": 40}, 
    {"a": 50, "b": 60} 
] 


updated_My_List = {}
updated_My_List['a'] = 0
updated_My_List['b'] = 0

for i in range(len(my_List)):
    updated_My_List['a'] += my_List[i]['a']
    updated_My_List['b'] += my_List[i]['b']


print(f"Combined Dictionary = {updated_My_List}")


#Done