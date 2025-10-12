info = {
'personal_data': {'name': 'Lauren', 'age': 20, 'major': 'Information Science', 'physical_features': {'color':
{'eye': 'blue', 'hair': 'brown' }, 'height': "5.8"}},
'other': {'favorite_colors': ['purple', 'green', 'blue', 'indigo'], 'interested_in': ['social media', 'intellectual property', 'copyright', 'music', 'books',] }
}
eye_color=info['personal_data']['physical_features']['color']['eye']
print(eye_color)
fav_color=info['other']['favorite_colors']
vowel='aeiou'
found=0
for i in fav_color:
    if i.lower()[0] in vowel:
        found=1
        break
    else:
        found=0
if found==1:
    print('yes')
else:
    print('false')
interest=info['other']['interested_in']
print(f"there are total {len(interest)} area and they are {interest}")
paisi=0
for i in interest:
    if i.lower()=='gadget':
        paisi=1
        break
    else:
        paisi=0
if paisi==1:
    print('Yes,He has interest in Gadget')
else:
    print('No,He is not interest in Gadget')
height=info['personal_data']['physical_features']['height']
if float(height)>5:
    print('his height is greater than 5ft')
else:
    print('his height is not greater than 5 ft')