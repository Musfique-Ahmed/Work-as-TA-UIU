dict1 = {"name": "Alice", "age": 25} 
dict2 = {"city": "Wonderland", "age": 30}

merged_dict = {}
for k,v in dict1.items():
    merged_dict[k] = v
for k,v in dict2.items():
    merged_dict[k] = v
    
print(merged_dict)