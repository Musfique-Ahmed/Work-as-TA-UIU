dict_list=[ 
    {"character": "Wednesday Addams", "trait": "Dark humor"}, 
    {"character": "Enid Sinclair", "trait": "Cheerful"}, 
    {"character": "Thing", "trait": "Helpful"}, 
    {"character": "Xavier Thorpe", "trait": "Artistic"}
]
key="character"
value=[]
for d in dict_list:
    for k ,v in d.items():
        if k==key:
            value.append(v)
print(value)
