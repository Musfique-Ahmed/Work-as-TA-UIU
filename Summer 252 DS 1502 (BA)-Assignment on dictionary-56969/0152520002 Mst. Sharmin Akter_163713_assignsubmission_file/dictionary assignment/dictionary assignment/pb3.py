marvel = {
    "Iron Man": "Tony Stark",
    "Captain America": "Steve Rogers",
    "Thor": "God of Thunder",
    "Hulk": "Bruce Banner"
}

check_key = input()

found = False
for k in marvel:
    if k == check_key:
        found = True
        break

if found:
    print(f"Does '{check_key}' exist? True")
else:
    print(f"Does '{check_key}' exist? False")