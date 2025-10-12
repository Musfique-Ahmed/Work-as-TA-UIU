dict_list = [
    {"a": 10, "b": 20},
    {"a": 30, "b": 40},
    {"a": 50, "b": 60}
]
combined_dict = {}

for i in dict_list:
    for key in i:
        if key in combined_dict:
            combined_dict[key] += i[key]
        else:
            combined_dict[key] = i[key]      #Q


print("Combined_dict:", combined_dict)