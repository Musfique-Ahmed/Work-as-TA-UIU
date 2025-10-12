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
        'interested_in': ['social media', 'intellectual property', 'copyright', 'music', 'books']
    }
}

# 1) Eye color
print("Eye color:", info['personal_data']['physical_features']['color']['eye'])

# 2) Favorite color starting with vowel
fav_colors = info['other']['favorite_colors']
vowel_colors = [c for c in fav_colors if c[0].lower() in 'aeiou']
print("Favorite color starting with vowel:", vowel_colors[0] if vowel_colors else False)

# 3) Interests
interests = info['other']['interested_in']
print("Number of interests:", len(interests), "->", interests)

# 4) Interest in gadgets
print("Interested in gadgets?", 'gadgets' in interests)

# 5) Height > 5
height = float(info['personal_data']['physical_features']['height'])
print("Height greater than 5 feet?", height > 5.0)
