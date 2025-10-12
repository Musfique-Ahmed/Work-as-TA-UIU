infos = {
    'personal_data': {
        'name': 'Lauren', 
        'age': 20, 
        'major': 'Information Science', 
        'physical_features': {
            'color': {
                'eye': 'blue', 
                'hair': 'brown' 
            }, 
            'height': "5.8"
        }
    },
    'other': {
        'favorite_colors': ['purple', 'green', 'blue', 'indigo'], 
        'interested_in': ['social media', 'intellectual property', 'copyright', 'music', 'books'] 
    }
}



eyecolor = infos['personal_data']['physical_features']['color']['eye']
print(eyecolor)


favcolor = infos['other']['favorite_colors']
vowel = 'aeiouAEIOU'
found = 0
for i in favcolor:
    if i.lower()[0] in vowel:
        found = 1 and print(i)
        break
    else:
        found = 0 and print('False')



interests = infos['other']['interested_in']
print(f"there are total {len(interests)} area and they are {interests}")
foundd = 0
for i in interests:
    if i.lower() == 'gadget':
        foundd = 1 and print('Yes,He has interest in Gadget')
        break
    else:
        foundd = 0 and print('No,He is not interest in Gadget')



height = infos['personal_data']['physical_features']['height']
if float(height) > 5:
    print('Height greater than 5ft')
else:
    print('Height not greater than 5 ft')  