sample_dict = {'apple': 5, 'banana': 2, 'orange': 3, 'grape': 4}
by_key = dict(sorted(sample_dict.items()))
print("Sorted by Key:", by_key)
by_value = dict(sorted(sample_dict.items(), key=lambda item: item[1]))
print("Sorted by Value:", by_value)