sample_dict = {
    'apple': 5, 'banana': 2, 
    'orange': 3, 
    'grape': 4
}
print("sorted by key:")
for key in sorted(sample_dict):
    print(f'{key}: {sample_dict[key]}')

sortedByValues = dict(sorted(sample_dict.items(), key = lambda kv: kv [1] ))
print(sortedByValues)