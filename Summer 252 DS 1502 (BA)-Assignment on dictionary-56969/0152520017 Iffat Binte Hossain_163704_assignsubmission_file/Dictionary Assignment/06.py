dict = {
    'Harry': 'Gryffindor', 
    'Dobby': 'None', 
    'Nearly Headless Nick': 'Gryffindor', 
    'Snape': 'Slytherin',
    'Cedric': 'Hufflepuff', 
    'Peeves the Poltergeist': 'None'
}
new_dict = {}

for i in dict:
    if dict[i] != 'None':
        new_dict[i] = dict[i]

print(new_dict)