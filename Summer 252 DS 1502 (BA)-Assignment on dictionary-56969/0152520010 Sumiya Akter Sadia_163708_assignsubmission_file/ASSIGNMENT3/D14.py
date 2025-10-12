nested_dict = {'a': {'key': 3}, 'b': {'key': 1}, 'c': {'key': 2}}

sorted_dict = dict(sorted(nested_dict.items(), key=lambda x: x[1]['key']))

for key, value in sorted_dict.items():
    
    print(f"{key} : {value}")
