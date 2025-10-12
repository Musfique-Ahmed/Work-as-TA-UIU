company_hr_register ={
101: {'name': 'Alice', 'age': 35, 'performance': 90,
'salary': 50000},
102: {'name': 'Bob', 'age': 58,'performance': 98,
'salary': 70000},
103: {'name': 'Charlie', 'age': 45, 'performance':
85, 'salary': 60000},
104: {'name': 'David', 'age': 60, 'performance':
75, 'salary': 55000},
105: {'name': 'Eve', 'age': 28, 'performance': 92,
'salary': 48000},
106: {'name': 'Frank', 'age': 50, 'performance':
55, 'salary': 52000},
107: {'name': 'Grace', 'age': 62, 'performance':
97, 'salary': 75000}
}
total_employee=0
total_bonus=0
updated_hr_reg={}
for key,value in company_hr_register.items():
    if value['age']>55:
        total_employee+=1
        if value['performance']>95:
            total_bonus+=15000
        else:
            total_bonus+=10000
        if value['performance']>=60:
            updated_hr_reg[key]={'name':value['name']}
print(total_employee)
print(total_bonus)
print(updated_hr_reg)