uiu_database = {
    "Jake Peralta": {
        "name": "Jake Peralta",
        "major": "Detective Work",
        "cgpa": 3.8,
        "completed_credits": 120
    },
    "Amy Santiago": {
        "name": "Amy Santiago",
        "major": "Detective Work",
        "cgpa": 4.0,
        "completed_credits": 125
    },
    "Terry Jeffords": {
        "name": "Terry Jeffords",
        "major": "Administration",
        "cgpa": 3.9,
        "completed_credits": 110
    },
    "Rosa Diaz": {
        "name": "Rosa Diaz",
        "major": "Undercover Operations",
        "cgpa": 3.85,
        "completed_credits": 100
    }
}


dictt = {}
dicttt = {}

for key, value in uiu_database.items():
    dictt[key] = {"cgpa": value["cgpa"], "completed_credits": value["completed_credits"]}
dicttt = dict(sorted(dictt.items(), key=lambda   x:x[1]['cgpa'], reverse='true'))

print(dicttt)