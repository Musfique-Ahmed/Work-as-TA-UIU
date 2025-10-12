dict1 = {"name": "Alice", "age": 25}
dict2 = {"city": "Wonderland", "age": 30}
new_dict={}
for key,value in dict1.items():
    new_dict[key]=value
for key,value in dict2.items():
    new_dict[key]=value
print(new_dict)