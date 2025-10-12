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

eye_color = info['personal_data']['physical_features']['color']['eye']

fav_colors = info['other']['favorite_colors']
vowels = ('a', 'e', 'i', 'o', 'u')
fav_color_starting_with_vowel = next((color for color in fav_colors if color.lower().startswith(vowels)), False)

interests = info['other']['interested_in']
number_of_interests = len(interests)
areas_of_interest = interests

has_gadgets_interest = any('gadget' in interest.lower() for interest in interests)

height_ft = float(info['personal_data']['physical_features']['height'])
height_greater_than_5 = height_ft > 5

print(eye_color)
print(fav_color_starting_with_vowel)
print(number_of_interests, areas_of_interest)
print(has_gadgets_interest)
print(height_greater_than_5)
