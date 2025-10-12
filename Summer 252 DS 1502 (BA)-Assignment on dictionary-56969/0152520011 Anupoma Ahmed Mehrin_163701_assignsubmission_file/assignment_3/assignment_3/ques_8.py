info = {
    'personal_data': {
        'name': 'Lauren',
        'age': 20,
        'major': 'Information Science',
        'physical_features':
          {
            'color': {'eye': 'blue', 'hair': 'brown'},
            'height': '5.8'
        }
    },
    'other': {
        'favorite_colors': ['purple', 'green', 'blue', 'indigo'],
        'interested_in': ['social media', 'intellectual property', 'copyright', 'music', 'books']
    }
}

eye_color = info['personal_data']['physical_features']['color']['eye']
print("Eye Color:", eye_color)
favorite_colors = info['other']['favorite_colors']
vowels = ('a', 'e', 'i', 'o', 'u')
fav_color_vowel = next((color for color in favorite_colors if color.lower().startswith(vowels)), False)
print("Favorite color starting with a vowel:", fav_color_vowel)

interests = info['other']['interested_in']
print("Number of areas of interest:", len(interests))
print("Areas of interest:", interests)

has_gadgets_interest = "gadgets" in [i.lower() for i in interests]
print("Interested in gadgets?", has_gadgets_interest)


height = float(info['personal_data']['physical_features']['height'])
print("Height greater than 5 feet?", height > 5.0)