info = { 

    'personal_data' : { 
        'name' : "Lauren" , 
        'age' : 20 , 
        'major' : "Information Science" , 
        'physical_features' : { 
            'color' : { 
                'eye' : "blue" , 
                'hair' : "brown" 
                } , 
            'height' : "5.8" 
            } 
            } , 

    'other' : { 
        'favorite_colors' : [ 
            'purple' , 
            'green' , 
            'blue' , 
            'indigo' 
            ] , 
        'interested_in' : [ 
                'social media' , 
                'intellectual property' , 
                'copyright' , 
                'music' , 
                'books' 
                ] 
            } 
        }


print(f"Eye color is {info['personal_data']['physical_features']['color']['eye']}.")

for i in info['other']['favorite_colors']:
    if i[0] == "A" or i[0] == "E" or i[0] == "I" or i[0] == "O" or i[0] == "U" or i[0] == "a" or i[0] == "e" or i[0] == "i" or i[0] == "o" or i[0] == "u":
        fav_Color = i
    else:
        fav_Color = False

print(fav_Color)

print(f"There are {len(info['other']['interested_in'])} areas of interest. This are:")

for i in info['other']['interested_in']:
    print(i, end=" ")
print()



if "gadgets" in info['other']['interested_in']:
    print("Yes! The person has interest in gadgets.")
else:
    print("No! The person has not interest in gadgets.")

height = float(info['personal_data']['physical_features']['height'])

if height > 5:
    print("Yes! The person has height greater than 5 feet.")
else:
    print("No! The person has not height greater than 5 feet.")




#Done