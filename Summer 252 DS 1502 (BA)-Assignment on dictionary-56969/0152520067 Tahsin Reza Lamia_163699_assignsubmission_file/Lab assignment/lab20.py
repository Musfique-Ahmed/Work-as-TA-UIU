clothing = {
    "headgear": ["red mask", "black helmet", "none", "yellow helmet"],
    "upper_body": ["red suit", "black jacket", "none"], 
    "lower_body": ["red pants", "black pants", "hawaiian pants", "none"], 
    "shoes": ["red boots", "black boots", "none"], 
    "weapon": ["cane", "none"]
}

stats = { "Strength": 0, "Stealth": 0, "Agility": 0 }

stat_effects ={
    "red mask": {"Stealth": 5},
    "red suit": {"Stealth": 10},
    "red pant": {"Agility": 3},
    "red boots": {"Agility: 2"},
    "cane": {"Stealth": 7}
}

conflicts = [
    ("red mask", "red pants"),
    ("black jacket", "red boots")
]

def choose_item(category, options):
    while True:
        print(f"Choose a {category} from the following options:{','.join(options)}")
        choice = input(f"Enter your choice for {category}:").strip().lower()
        if choice =="":
            choice = "none"
        if choice not in options:
            print("Invalid choice,please choose again.")
        else:
            return choice
        
outfit ={}

for category in ["headgear","uupper_body","lower_body","shoes"]:
    while True:
        choice = choose_item(category, clothing[category])

        conflicts_found = False
        for (item1, item2) in conflicts:
            selected_items = outfit.values()
            if (choice ==item1 and item2 in selected_items) or (choice == item2 and item1 in selected_items):
                print(f"Conflict detected: {item1} cannot be worn with {item2}. Please choose again.")
                conflicts_found = True
                break
            if not conflicts_found:
                outfit[category] = choice
                break

weapon_options= clothing["weapon"][:]

if outfit.get("upper_body") =="red suit" and "cane" not in weapon_options:
    weapon_options.append("cane")
weapon_choice = choose_item("weapon", weapon_options)
outfit["weapon"] = weapon_choice

for item in outfit.values():
    if item in stat_effects:
        for stat, value in stat_effects[item].items():
            stats[stat] += value

print("\nDaredevil's Outfit:")
for category, item in outfit.items():
    print(f"{category.replace('_',' ').capitalize()}:{item.capitalize()}")

    print("\nDaredevil's Stats:")
    for stat, value in stats.items():
        print(f"{stat}:{value}")
        