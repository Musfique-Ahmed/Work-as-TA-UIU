sample_dict = {'apple': 5, 'banana': 2, 'orange': 3, 'grape': 4}
sorted_by_key = dict(sorted(sample_dict.items()))
print("Sorted by Key:", sorted_by_key)
sorted_by_value = dict(sorted(sample_dict.items(), key=lambda item: item[1]))
print("Sorted by Value:", sorted_by_value)
