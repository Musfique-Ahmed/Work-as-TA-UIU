data = {
    'Harry': 'Gryffindor',
    'Dobby': None,
    'Nearly Headless Nick': 'Gryffindor',
    'Snape': 'Slytherin',
    'Cedric': 'Hufflepuff',
    'Peeves the Poltergeist': None
}


keys_to_remove = []

for k, v in data.items():
    if v is None:
        keys_to_remove.append(k)

for k in keys_to_remove:
    del data[k]

print(data)
