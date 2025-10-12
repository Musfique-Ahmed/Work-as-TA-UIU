info = { 
    'personal_data': {
        'name': 'Lauren',
        'age': 20,
        'major': 'Information Science',
        'physical_features': {
            'color':  {'eye': 'blue', 'hair': 'brown' },
            'height': "5.8"
        }
    },  
    'other': {
        'favorite_colors': ['purple', 'green', 'blue', 'indigo'],
        'interested_in': ['social media', 'intellectual property', 'copyright', 'music', 'books']
    }  
}

personal = info.get ("personal_data", {})
physical_info = personal.get ("physical_features", {})
other = info.get ("other",{})
eye_colour = physical_info.get ("color", {}).get("eye")
print("Eye colour:", eye_colour)

favourite_color = other.get("favourite_colors", [])
vowel = "aeiou"

vowel_colour = False

for i in favourite_color:
    if i[0] in vowel:
        vowel_colour = i
        break
print("Favourite colour starting with a vowel:", vowel_colour)

interest = other.get("interested_in", [])
number = len(interest)
print("Number of areas:", number)
print("Interests:", interest)

for i in interest:
    if i == "gadgets":
        print("Yes")
        break
    else:
        print("No")
        break

height = float (physical_info.get("height", "0"))
if height>5:
    print("Height greater than 5 feet: Yes")
else:
    print("Height greater than 5 feet: No")

