info = {
 'personal_data': {'name': 'Lauren', 'age': 20, 
                   'major': 'Information Science',
                   'physical_features': {'color': {'eye': 'blue', 'hair': 'brown'}, 'height': "5.8"}},
 'other': {'favorite_colors': ['purple', 'green', 'blue', 'indigo'], 
           'interested_in': ['social media', 'intellectual property', 'copyright', 'music', 'books']}
}
print("Eye Color:", info['personal_data']['physical_features']['color']['eye'])
colors = info['other']['favorite_colors']
found = False
for c in colors:
    if c[0].lower() in 'aeiou':
        found = c
        break
print("Favorite color starting with vowel:", found if found else False)
print("Number of interests:", len(info['other']['interested_in']))
print("Interests:", info['other']['interested_in'])
print("Interested in gadgets:", "gadgets" in info['other']['interested_in'])
height = float(info['personal_data']['physical_features']['height'])
print("Height greater than 5 feet:", height > 5)