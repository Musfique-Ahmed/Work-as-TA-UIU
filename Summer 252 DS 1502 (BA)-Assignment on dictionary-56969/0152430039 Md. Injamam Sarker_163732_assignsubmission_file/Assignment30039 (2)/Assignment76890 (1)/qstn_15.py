lst = [('Rabbit', 7), ('Elephant', 15), ('Squirrel', 3), ('Cat', 9), ('Dog', 12)]
d = dict(lst)
sorted_d = dict(sorted(d.items(), key=lambda x: x[1], reverse=True))
print(d)
print(sorted_d)
