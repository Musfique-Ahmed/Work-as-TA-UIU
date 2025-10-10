dict_list = [
    {"a": 10, "b": 20},
    {"a": 30, "b": 40},
    {"a": 50, "b": 60}
]
combined_dict={}
for d in dict_list:
    for key, value in d.items():
        combined_dict[key] = combined_dict.get(key, 0) + value
print("combined_dict =", combined_dict)