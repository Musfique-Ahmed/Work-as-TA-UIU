n=input()
found=0
marvel = { "Iron Man": "Tony Stark", "Captain America": "Steve Rogers", "Thor": "God ofThunder", "Hulk": "Bruce Banner" }
for  key in marvel.keys():
    if n==key.lower():
        found=1
        break
    else:
        found=0
if found==1:
     print (f'does {n} exist?true')
else:
     print (f'does {n} exist?false')