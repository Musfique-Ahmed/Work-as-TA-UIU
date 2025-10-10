def extract_values(dict_list, key):
    return [d[key] for d in dict_list if key in d]
characters = [
    {"character": "Wednesday Addams", "trait": "Dark humor"},
    {"character": "Enid Sinclair", "trait": "Cheerful"},
    {"character": "Thing", "trait": "Helpful"},
    {"character": "Xavier Thorpe", "trait": "Artistic"}
]
key1 = "character"
print(extract_values(characters, key1))
strangers = [
    {"character": "Eleven", "power": "Telekinesis"},
    {"character": "Mike Wheeler", "power": "Loyalty"},
    {"character": "Will Byers", "power": "Survival"},
    {"character": "Max Mayfield", "power": "Bravery"}
]
key2 = "power"
print(extract_values(strangers, key2))
