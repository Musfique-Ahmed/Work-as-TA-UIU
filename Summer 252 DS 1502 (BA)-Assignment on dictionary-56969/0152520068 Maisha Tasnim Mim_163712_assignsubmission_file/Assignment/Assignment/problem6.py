
words = {
    'Harry': 'Gryffindor',
    'Dobby': None,
    'Nearly Headless Nick': 'Gryffindor',
    'Snape': 'Slytherin',
    'Cedric': 'Hufflepuff',
    'Peeves the Poltergeist': None
}

newdict = {}
for k, v in words.items():
    if v is not None:
        newdict[k] = v

print(newdict)