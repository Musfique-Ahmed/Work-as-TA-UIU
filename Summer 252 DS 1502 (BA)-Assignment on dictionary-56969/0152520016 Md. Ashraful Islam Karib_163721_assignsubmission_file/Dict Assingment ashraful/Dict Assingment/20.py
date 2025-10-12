clothing = {
"headgear": ["red mask", "black helmet", "none", "yellow helmet"], "upper_body": ["red suit", "black jacket", "none"], "lower_body": ["red pants", "black pants", "hawaiian pants", "none"], "shoes": ["red boots", "black boots", "none"], "weapon": ["cane", "none"]
}
stats = { "Strength": 0, "Stealth": 0, "Agility": 0 }
outfit={}
head=input('Choose a headgear from the following options: red mask, black helmet, none\nEnter your choice for headgear:')
outfit['headgear']=head
if head =='red mask':
    stats["Stealth"]+=5
elif head=='black helmet':
    stats["Stealth"]+=3
elif head=='yellow helmet':
    stats["Stealth"]+=2


upper=input('Choose a upper_body from the following options: red suit, black jacket, none\nEnter your choice for upper_body: ')
outfit['upper_body']=upper
if upper=='red suit':
    stats['Strength']+=10
elif upper=='black jacket':
    stats['Strength']+=5

lower=input('Choose a lower_body from the following options: red pants, black pants, none\nEnter your choice for lower_body:')
outfit['lower_body']=lower
if lower=='red pants':
    stats["Agility"]+=3
elif lower=='black pants':
    stats["Agility"]+=1

shoe=input('Choose a shoes from the following options: red boots, black boots, none\nEnter your choice for shoes:')
outfit['shoes']=shoe
if shoe=='red boots':
    stats["Agility"]+=2
elif shoe=='black boots':
    stats["Agility"]+=1

ostro=input('Choose a weapon from the following options: cane, none\nEnter your choice for weapon: ')
outfit['weapon']=ostro
if ostro=='cane' and upper=='red suit':
    stats["Strength"] += 7
if outfit["headgear"]=='red mask' and outfit["lower_body"]=='red pants':
     print("Conflict: Red mask cannot be worn with Red pants!")
if outfit["upper_body"] == "black jacket" and outfit["shoes"] == "red boots":
    print("Conflict: Black jacket cannot be worn with Red boots!")
print()
print('Daredevil Outfit')
for key,value in outfit.items():
        key=key.title()
        value=value.title()
        print(f'{key}:{value}')
        print()
print('Daredevil Stats')
for key,value in stats.items():
        key=key.title()
        print(f'{key}:{value}')


    