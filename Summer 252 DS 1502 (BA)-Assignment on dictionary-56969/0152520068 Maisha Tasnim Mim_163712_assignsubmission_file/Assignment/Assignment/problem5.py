dict_list = [
    {"a": 10, "b": 20},
    {"a": 30, "b": 40},
    {"a": 50, "b": 60}
]
combined_dict={}
for i in dict_list:
    for k,v in i.items():
        combined_dict[k] = combined_dict.get(k, 0) + v
print("combined_dict =",combined_dict)