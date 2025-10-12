company_hr_register = {
    101: {'name': 'Alice', 'age': 35, 'performance': 90, 'salary': 50000},
    102: {'name': 'Bob', 'age': 58, 'performance': 98, 'salary': 70000},
    103: {'name': 'Charlie', 'age': 45, 'performance': 85, 'salary': 60000},
    104: {'name': 'David', 'age': 60, 'performance': 75, 'salary': 55000},
    105: {'name': 'Eve', 'age': 28, 'performance': 92, 'salary': 48000},
    106: {'name': 'Frank', 'age': 50, 'performance': 55, 'salary': 52000},
    107: {'name': 'Grace', 'age': 62, 'performance': 97, 'salary': 75000}
}

updated = {}
total_bonus = 0

for e_id, value in company_hr_register.items():
    bonus = 0
    if value['performance'] < 60:
        continue
    if value['age'] > 55:
        bonus += 10000
    if value['performance'] > 95:
        bonus += 5000
    if bonus > 0:
        updated[e_id] = {'name': value['name']}
        total_bonus += bonus

print("Total Employees =", len(updated))
print("Total Bonus Amount =", total_bonus)
print("Updated Company HR Register =", updated)
