wed_list = [
    {"character": "Wednesday Addams", 
    "trait": "Dark humor"}, 
    {"character": "Enid Sinclair", 
    "trait": "Cheerful"}, 
    {"character": "Thing", 
    "trait": "Helpful"}, 
    {"character": "Xavier Thorpe", 
    "trait": "Artistic"} 
] 

key = input("Enter a key: ")
values = []

for i in wed_list:
    if key in i:
        values.append(i[key])

print(values)