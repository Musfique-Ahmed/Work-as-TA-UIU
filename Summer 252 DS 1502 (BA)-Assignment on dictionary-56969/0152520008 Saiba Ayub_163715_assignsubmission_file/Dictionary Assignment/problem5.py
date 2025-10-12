dict_list = [ 
    {"a": 10, "b": 20}, 
    {"a": 30, "b": 40}, 
    {"a": 50, "b": 60} 
] 
combined_dict = {"a": 0,"b": 0}

for i in dict_list:
    for k,v in i.items():
        if k in combined_dict:
            combined_dict[k] += v

print("Combined_dict:", combined_dict)

