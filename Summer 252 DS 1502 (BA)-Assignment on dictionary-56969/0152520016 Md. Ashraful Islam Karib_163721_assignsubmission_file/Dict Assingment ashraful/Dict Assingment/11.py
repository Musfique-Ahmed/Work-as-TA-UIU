sample_dict = {'apple': 5, 'banana': 2, 'orange':
3, 'grape': 4}
guchano_key=dict(sorted(sample_dict.items()))
guchano_value=dict(sorted(sample_dict.items(),key=lambda x: x[1]))
print(f'sorted by key {guchano_key}')
print(f'sorted by value{guchano_value}')
