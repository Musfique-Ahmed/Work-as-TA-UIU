dictionary = {
    'x': 500, 'y': 5874, 'z': 560
}
maxi = dictionary['x']
for k,v in dictionary.items():
    if v>maxi:
        maxi = v
print("Maximum Value:", maxi)

mini = dictionary['x']
for k,v in dictionary.items():
    if v<mini:
        mini = v
print("Minimum Value:", mini)
