info = {
    'personal_data': {
        'name': 'Lauren',
        'age': 20,
        'major': 'Information Science',
        'physical_features': {
            'color': {'eye': 'blue', 'hair': 'brown'},
            'height': "5.8"
        }
    },
    'other': {
        'favorite_colors': ['purple', 'green', 'blue', 'indigo'],
        'interested_in': ['social media', 'intellectual property',
                          'copyright', 'music', 'books']
    }
}

print("Eye color:", info['personal_data']['physical_features']['color']['eye'])

found = False
for color in info['other']['favorite_colors']:
    if color[0].lower() in ['a', 'e', 'i', 'o', 'u']:
        found = color
        break
if found:
    print("Favorite color starts with vowel:", found)
else:
    print(False)

print("Total interests:", len(info['other']['interested_in']))
print("Interests are:", info['other']['interested_in'])

if "gadgets" in info['other']['interested_in']:
    print("Interested in gadgets")
else:
    print("Not interested in gadgets")

height = float(info['personal_data']['physical_features']['height'])
if height > 5:
    print("Height is greater than 5 feet")
else:
    print("Height is not greater than 5 feet")
