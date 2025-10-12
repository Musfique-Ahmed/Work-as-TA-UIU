dict_list = [
{"a": 10, "b": 20},
{"a": 30, "b": 40},
{"a": 50, "b": 60}
]
new_dict={}
value_a=0
value_b=0
for i in range(len(dict_list)):
    value_a+=dict_list[i]['a']
    value_b+=dict_list[i]['b']
new_dict['a']=value_a
new_dict['b']=value_b
print(new_dict)