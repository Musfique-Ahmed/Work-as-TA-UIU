dict_list = [
    {"a": 10, "b": 20},
    {"a": 30, "b": 40},
    {"a": 50, "b": 60}
]

combined_dict = {}
for d in dict_list:
    for k, v in d.items():
        combined_dict[k] = combined_dict.get(k, 0) + v

print("Combined Dictionary:", combined_dict)
