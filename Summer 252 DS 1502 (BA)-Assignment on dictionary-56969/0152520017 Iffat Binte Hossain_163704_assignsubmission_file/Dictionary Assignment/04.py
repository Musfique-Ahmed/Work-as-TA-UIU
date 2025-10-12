dict1 = {
    "name": "Alice", 
    "age": 25
}
dict2 = {
    "city": "Wonderland", 
    "age": 30
}

merged_dict = {}



for i in dict1:
    merged_dict[i] = dict1[i]
for j in dict2:
    merged_dict[j] = dict2[j]

print(merged_dict)