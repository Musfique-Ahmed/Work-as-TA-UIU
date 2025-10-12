uiu_database = {
    "Jake Peralta": {"name": "Jake Peralta", "major": "Detective Work", "cgpa": 3.8, "completed_credits": 120},
    "Amy Santiago": {"name": "Amy Santiago", "major": "Detective Work", "cgpa": 4.0, "completed_credits": 125},
    "Terry Jeffords": {"name": "Terry Jeffords", "major": "Administration", "cgpa": 3.9, "completed_credits": 110},
    "Rosa Diaz": {"name": "Rosa Diaz", "major": "Undercover Operations", "cgpa": 3.85, "completed_credits": 100}
}

optimized = {}

for name, value in uiu_database.items():
    optimized[name] = {
        "cgpa": value["cgpa"],
        "completed_credits": value["completed_credits"]
    }

optimized = dict(sorted(optimized.items(), key=lambda x: x[1]['cgpa'], reverse=True))

for key, value in optimized.items():
    print(f"{key} : {value}")
