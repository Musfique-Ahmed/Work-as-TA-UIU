item = {
    'x': 500,
    'y': 5874,
    'z': 560
}

value = list(item.values())
maxi = value[0]
min = value[0]

for i in value:
    if i>maxi:
        maxi = i
    if i<min:
        min = i

print("Maximum Value:", maxi)
print("Minimum Value:", min)