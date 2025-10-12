dict1 = {
    "name": "Alice",
    "age": 25
    }
dict2 = {
    "city": "Wonderland",
    "age": 30
    }


mergeddict = {**dict1, **dict2}
print("merged_dict =",mergeddict)