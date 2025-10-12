data = [
    {"character": "Wednesday Addams", "trait": "Dark humor"},
    {"character": "Enid Sinclair", "trait": "Cheerful"},
    {"character": "Thing", "trait": "Helpful"},
    {"character": "Xavier Thorpe", "trait": "Artistic"}
]
key = "character"
values = [d[key] for d in data]
print(values)