dict_list = [
    {"a": 10, "b": 20},
    {"a": 30, "b": 40},
    {"a": 50, "b": 60}
]
combined = {}
for d in dict_list:
    for key, value in d.items():
        combined[key] = combined.get(key, 0) + value
print(combined)