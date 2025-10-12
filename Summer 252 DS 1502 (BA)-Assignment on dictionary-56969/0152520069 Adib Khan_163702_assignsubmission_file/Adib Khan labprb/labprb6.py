words = {
    'Harry': 'Gryffindor',
    'Dobby': None,
    'Nearly Headless Nick': 'Gryffindor',
    'Snape': 'Slytherin',
    'Cedric': 'Hufflepuff',
    'Peeves the Poltergeist': None
}
newdict={key: value for key, value in words.items() if value is not None}
print(newdict)



