hogwarts = {
    'Harry': 'Gryffindor',
    'Dobby': None,
    'Nearly Headless Nick': 'Gryffindor',
    'Snape': 'Slytherin',
    'Cedric': 'Hufflepuff',
    'Peeves the Poltergeist': None
}
new_dict = {}
for k,v in hogwarts.items():
    if v is not None:
        new_dict[k] = v

print(new_dict)
