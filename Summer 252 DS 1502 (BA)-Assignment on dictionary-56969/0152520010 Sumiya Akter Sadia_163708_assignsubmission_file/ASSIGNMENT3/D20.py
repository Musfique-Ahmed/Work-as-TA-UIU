clothing = { 
    "headgear": ["red mask", "black helmet", "none", "yellow helmet"],
    "upper_body": ["red suit", "black jacket", "none"],
    "lower_body": ["red pants", "black pants", "hawaiian pants", "none"],
    "shoes": ["red boots", "black boots", "none"],
    "weapon": ["cane", "none"] 
} 

stats = { "Strength": 0, "Stealth": 0, "Agility": 0 }

outfit = {}

outfit["headgear"] = input("Choose headgear: ")
outfit["upper_body"] = input("Choose upper body: ")
outfit["lower_body"] = input("Choose lower body: ")
outfit["shoes"] = input("Choose shoes: ")

if outfit["upper_body"] == "red suit":
    outfit["weapon"] = "cane"
else:
    outfit["weapon"] = input("Choose weapon: ")

for key, value in outfit.items():
    
