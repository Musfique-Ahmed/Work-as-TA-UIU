dict1=[ {"character": "Wednesday Addams", "trait":
"Dark humor"},
{"character": "Enid Sinclair", "trait":
"Cheerful"},
{"character": "Thing", "trait": "Helpful"},
{"character": "Xavier Thorpe", "trait": "Artistic"}
]
key=input()
value_list=[]
for i in dict1:
    values=i[key]
    value_list.append(values)

print(value_list)