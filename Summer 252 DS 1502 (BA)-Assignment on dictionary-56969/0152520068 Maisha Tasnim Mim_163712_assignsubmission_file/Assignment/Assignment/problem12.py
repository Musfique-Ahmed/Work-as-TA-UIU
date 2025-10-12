def extract_values(dict_list, k):
    return [d[k] for d in dict_list if k in d]
characters = [
    {"character": "Wednesday Addams", "trait": "Dark humor"},
    {"character": "Enid Sinclair", "trait": "Cheerful"},
    {"character": "Thing", "trait": "Helpful"},
    {"character": "Xavier Thorpe", "trait": "Artistic"}
]
k1 = "character"
print(extract_values(characters, k1))
strangers = [
    {"character": "Eleven", "power": "Telekinesis"},
    {"character": "Mike Wheeler", "power": "Loyalty"},
    {"character": "Will Byers", "power": "Survival"},
    {"character": "Max Mayfield", "power": "Bravery"}
]
k2 = "power"
print(extract_values(strangers, k2))