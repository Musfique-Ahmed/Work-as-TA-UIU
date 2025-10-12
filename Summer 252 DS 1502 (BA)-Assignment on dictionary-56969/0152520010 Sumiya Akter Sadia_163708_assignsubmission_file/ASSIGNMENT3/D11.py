sample_dict = {
    'apple': 5,
    'banana': 2,
    'orange': 3,
    'grape': 4
} 
sorted_key=dict(sorted(sample_dict.items()))
print(f"Sorted by key: {sorted_key}")
sorted_value=dict(sorted(sample_dict.items(),key=lambda x:x[1]))
print(f"Sorted by value: {sorted_value}")

