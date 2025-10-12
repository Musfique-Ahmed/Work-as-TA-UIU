dict1={'Harry': 'Gryffindor', 'Dobby': None, 'Nearly Headless Nick': 'Gryffindor', 'Snape': 'Slytherin','Cedric': 'Hufflepuff', 'Peeves the Poltergeist':None}
new_dict={}
for key,value in dict1.items():
    if value==None:
        continue
    else:
        new_dict[key]=value
print(new_dict)