hr_records = {
    "Alice": {"age": 57, "performance": 96, "bonus": 0},
    "Bob": {"age": 54, "performance": 97, "bonus": 0},
    "Charlie": {"age": 60, "performance": 58, "bonus": 0},
    "David": {"age": 45, "performance": 99, "bonus": 0},
    "Eve": {"age": 59, "performance": 88, "bonus": 0},
    "Frank": {"age": 50, "performance": 55, "bonus": 0}
}

updated_records = {}
for name, info in hr_records.items():
    if info["performance"] < 60:
        continue
    bonus = 0
    if info["age"] > 55:
        bonus += 10000
    if info["performance"] > 95:
        bonus += 5000
    info["bonus"] = bonus
    updated_records[name] = info

total_employees = len(updated_records)
total_bonus = sum(emp["bonus"] for emp in updated_records.values())

print(total_employees)
print(total_bonus)
print(updated_records)
