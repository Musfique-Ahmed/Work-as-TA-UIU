clothing = {
    'headgear':   ["Red Mask",  "Black Helmet",  "Yellow Helmet",  "none"], 
    'upper_body': ["Red Suit",  "Black Jacket",  "none"], 
    'lower_body': ["Red Pants", "Black Pants",   "Hawaiian Pants", "none"], 
    'shoes':      ["Red Boots", "Black Boots",   "none"], 
    'weapon':     ["Cane", "none"]
}
stats = {
    'Strength': 0, 
    'Stealth': 0, 
    'Agility': 0 
}


#-----------------------------------------------------HEAD GEAR-----------------------------------------------------
def head_Gear_Input_Function():
    global head_Gear_Input
    head_Gear_Input =  input("Choose a headgear from the following options:\n['Red Mask', 'Black Helmet', 'Yellow Helmet', 'none']\n->").lower()
head_Gear_Input_Function()

head_Gear_Selected = ""

while isinstance(head_Gear_Input, str):

    if head_Gear_Input == "none" or head_Gear_Input == "":
        head_Gear_Selected = clothing["headgear"][3]
        break
    elif head_Gear_Input == "red mask":
        head_Gear_Selected = clothing['headgear'][0]
        stats['Stealth'] += 5
        break
    elif head_Gear_Input == "black helmet":
        head_Gear_Selected = clothing['headgear'][1]
        break
    elif head_Gear_Input == "yellow helmet":
        head_Gear_Selected = clothing['headgear'][2]
        break
    else:
        print("You selected the wrong headgear!", end=" ")
        head_Gear_Input_Function()





#-----------------------------------------------------UPPER BODY-----------------------------------------------------
def upper_Body_Input_Function():
    global upper_Body_Input
    upper_Body_Input = input("Choose a upper body from the following options:\n['Red Suit', 'Black Jacket', 'none']\n->").lower()
upper_Body_Input_Function()

upper_Body_Selected = ""
weapon_Unlocked = False

while isinstance(upper_Body_Input, str):

    if upper_Body_Input == "none" or upper_Body_Input == "":
        upper_Body_Selected = clothing['upper_body'][2]
        break
    elif upper_Body_Input == "red suit":
        upper_Body_Selected = clothing["upper_body"][0]
        stats['Strength'] += 10
        weapon_Unlocked = True
        print("Cane weapon unlocked.")
        break
    elif upper_Body_Input == "black jacket":
        upper_Body_Selected = clothing["upper_body"][1]
        break
    else:
        print("You selected the wrong upper body!", end=" ")
        upper_Body_Input_Function()





#-----------------------------------------------------LOWER BODY-----------------------------------------------------
def lower_Body_Input_Function():
    global lower_Body_Input
    lower_Body_Input = input("Choose a lower body from the following options:\n['Red Pants', 'Black Pants', 'Hawaiian Pants', 'none']\n->").lower()
lower_Body_Input_Function()

lower_Body_Selected = ""

while isinstance(lower_Body_Input, str):

    if lower_Body_Input == "none" or lower_Body_Input == "":
        lower_Body_Selected = clothing['lower_body'][3]
        break
    elif lower_Body_Input == "red pants":
        if head_Gear_Selected == "Red Mask":
            print("You have selected the Red Mask.\nNote: Red Pants cannot be worn with this Red Mask.")
            lower_Body_Input_Function()
        else:
            lower_Body_Selected = clothing['lower_body'][0]
            stats['Agility'] += 3
            break
    elif lower_Body_Input == "black pants":
        lower_Body_Selected = clothing['lower_body'][1]
        break
    elif lower_Body_Input == "hawaiian pants":
        lower_Body_Selected = clothing['lower_body'][2]
        break
    else:
        print("You selected the wrong lower body!", end=" ")
        lower_Body_Input_Function()





#-----------------------------------------------------SHOES-----------------------------------------------------
def shoes_Input_Function():
    global shoes_Input
    shoes_Input = input("Choose a shoes from the following options:\n['Red Boots', 'Black Boots', 'none']\n->").lower()
shoes_Input_Function()

shoes_Selected = ""

while isinstance(shoes_Input, str):

    if shoes_Input == "none" or shoes_Input == "":
        shoes_Selected = clothing['shoes'][2]
        break
    elif shoes_Input == "red boots":
        if upper_Body_Selected == "Black Jacket":
            print("You have selected the Black Jacket.\nNote: Red Boots cannot be worn with this Black Jacket.")
            shoes_Input_Function()
        else:
            shoes_Selected = clothing['shoes'][0]
            stats['Agility'] += 2
            break
    elif shoes_Input == "black boots":
        shoes_Selected = clothing['shoes'][1]
        break
    else:
        print("You selected the wrong shoes!", end=" ")
        shoes_Input_Function()





#-----------------------------------------------------WEAPON-----------------------------------------------------
def weapon_Input_Function():
    global weapon_Input
    weapon_Input = input("Choose a weapon from the following options:\n['Cane', 'none']\n->").lower()
weapon_Input_Function()

weapon_Selected = ""

while isinstance(weapon_Input, str):

    if weapon_Input == "none" or weapon_Input == "":
        weapon_Selected = clothing['weapon'][1]
        break
    elif weapon_Input == "cane":
        if weapon_Unlocked == True:
            weapon_Selected = clothing['weapon'][0]
            stats['Strength'] += 7
            break
        else:
            print("Wrong suit! Weapon not unlocked.")     
            weapon_Selected = clothing['weapon'][1] 
            break
    else:
        print("You selected the wrong weapon!", end=" ")
        weapon_Input_Function()







print("\n\nDaredevil's Outfit:")
print(f"Head Gear: {head_Gear_Selected}")
print(f"Upper Body: {upper_Body_Selected}")
print(f"Lower Body: {lower_Body_Selected}")
print(f"Shoes: {shoes_Selected}")
print(f"Weapon: {weapon_Selected}\n\n")

print("Daredevil's Stats:")
print(f"Strenth:", stats['Strength'])
print(f"Stealth:", stats['Stealth'])
print(f"Agility:", stats['Agility'])


#Done