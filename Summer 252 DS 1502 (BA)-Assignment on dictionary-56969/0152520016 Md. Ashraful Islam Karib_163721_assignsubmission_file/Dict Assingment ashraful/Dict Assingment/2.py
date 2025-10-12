dict1={'x': 500, 'y': 5874, 'z': 560} 
maxi=0
for value in dict1.values():
    if value>maxi:
        maxi=value
print(maxi)