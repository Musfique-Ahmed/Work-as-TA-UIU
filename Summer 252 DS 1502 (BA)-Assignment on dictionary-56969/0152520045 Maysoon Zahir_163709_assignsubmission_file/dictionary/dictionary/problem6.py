data = {'Harry': 'Gryffindor', 'Dobby': None, 
        'Nearly Headless Nick': 'Gryffindor', 'Snape': 'Slytherin', 
        'Cedric': 'Hufflepuff', 'Peeves': None}
cleaned = {k: v for k, v in data.items() if v is not None}
print(cleaned)