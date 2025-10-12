data = [('Rabbit', 7), ('Elephant', 15), ('Squirrel', 3), ('Cat', 9), ('Dog', 12)]
d = dict(data)
print("Converted Dictionary:", d)
sorted_d = dict(sorted(d.items(), key=lambda item: item[1], reverse=True))
print("Sorted Dictionary:", sorted_d)