combined_dict = {}
dict_list = [
{"a": 10, "b": 20},
{"a": 30, "b": 40},
{"a": 50, "b": 60}
]
for dicts in  dict_list:
    for key , value in dicts.items() :
       combined_dict[key]=combined_dict.get(key,0)+value
print(combined_dict)