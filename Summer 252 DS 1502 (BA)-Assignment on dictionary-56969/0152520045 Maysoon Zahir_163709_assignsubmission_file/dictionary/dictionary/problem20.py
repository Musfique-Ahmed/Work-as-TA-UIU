clothing = {
    "headgear": ["red mask", "black helmet", "none", "yellow helmet"],
    "upper_body": ["red suit", "black jacket", "none"],
    "lower_body": ["red pants", "black pants", "none"],
    "shoes": ["red boots", "black boots", "none"],
    "weapon": ["cane", "none"]
}
stats = {"Strength": 0, "Stealth": 0, "Agility": 0}
outfit = {}
for category, options in clothing.items():
    print("Choose a", category, "from:", ", ".join(options))
    choice = "none"  # default for simplicity
    outfit[category] = choice
print("Daredevil's Outfit:", outfit)
print("Daredevil's Stats:", stats)