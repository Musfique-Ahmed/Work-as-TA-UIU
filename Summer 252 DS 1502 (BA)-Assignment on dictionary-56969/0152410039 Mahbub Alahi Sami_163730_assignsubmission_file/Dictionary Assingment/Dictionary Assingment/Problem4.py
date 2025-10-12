# The input dictionaries
dict1 = {"name": "Alice", "age": 25}
dict2 = {"city": "Wonderland", "age": 30}

# Merge the dictionaries into a new one
merged_dict = {**dict1, **dict2}

# Print the new merged dictionary
print(f"merged_dict = {merged_dict}")