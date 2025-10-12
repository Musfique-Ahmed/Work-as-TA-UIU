word=[('Rabbit', 7), ('Elephant', 15), ('Squirrel', 3),
('Cat', 9), ('Dog', 12)]
dict1={}
for i in word:
    dict1[i[0]]=i[1]
sorted_dict=dict(sorted(dict1.items(),key=lambda x: x[1],reverse='true'))
print(dict1)
print(sorted_dict)