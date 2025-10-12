marvel = { 
    "Iron Man": "Tony Stark", 
    "Captain America": "Steve Rogers", 
    "Thor": "God of Thunder", 
    "Hulk": "Bruce Banner" 
}

n = input()

if n in marvel:
    print(f"Does {n} exist? {True}")
else:
    print(f"Does {n} exist? {False}")