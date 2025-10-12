dictt = [
    {"character": "Wednesday Addams", "trait": "Dark humor"},
    {"character": "Enid Sinclair", "trait": "Cheerful"},
    {"character": "Thing", "trait": "Helpful"},
    {"character": "Xavier Thorpe", "trait": "Artistic"}
]


search = input()
values = []
for i in dictt:
    value = i[search]
    values.append(value)
print(values)



