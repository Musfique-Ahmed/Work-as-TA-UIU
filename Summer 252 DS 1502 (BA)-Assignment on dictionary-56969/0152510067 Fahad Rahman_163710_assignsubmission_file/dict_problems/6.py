data = {
    'Harry': 'Gryffindor',
    'Dobby': None,
    'Nearly Headless Nick': 'Gryffindor',
    'Snape': 'Slytherin',
    'Cedric': 'Hufflepuff',
    'Peeves the Poltergeist': None
}

cleaned = {k: v for k, v in data.items() if v is not None}
print("Cleaned Dictionary:", cleaned)
