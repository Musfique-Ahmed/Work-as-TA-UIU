company_Hr_Register ={
101: {'name': 'Alice',   'age': 35, 'performance': 90, 'salary': 50000},
102: {'name': 'Bob',     'age': 58, 'performance': 98, 'salary': 70000},
103: {'name': 'Charlie', 'age': 45, 'performance': 85, 'salary': 60000},
104: {'name': 'David',   'age': 60, 'performance': 75, 'salary': 55000},
105: {'name': 'Eve',     'age': 28, 'performance': 92, 'salary': 48000},
106: {'name': 'Frank',   'age': 50, 'performance': 55, 'salary': 52000},
107: {'name': 'Grace',   'age': 62, 'performance': 97, 'salary': 75000}
}


terminated_Key_List = []
eligible_Bonus_Key_List = []
updated_Company_Hr_Register = {}


over_Age_Bonus = 10000
performance_Bonus = 5000
over_Age_Count = 0
performance_Count = 0
both_Count = 0


for key, value in company_Hr_Register.items():
    i = 0
    if company_Hr_Register[key]['performance'] < 60:
        terminated_Key_List.append(key)
        company_Hr_Register[key]['terminated'] = "Yes"
    elif company_Hr_Register[key]['performance'] > 95:
        performance_Count += 1
        if key in eligible_Bonus_Key_List:
            pass
        else:
            eligible_Bonus_Key_List.append(key)
        if i == 0:
            i += 1

    if company_Hr_Register[key]['age'] > 55:
        if key in terminated_Key_List:
            pass
        else:
            over_Age_Count += 1
            if key in eligible_Bonus_Key_List:
                pass
            else:
                eligible_Bonus_Key_List.append(key)
            if i == 1:
                both_Count +=1

not_Both_Count = (performance_Count - both_Count) + (over_Age_Count - both_Count)
total_Count = both_Count + not_Both_Count 
total_Over_Age_Bonus = over_Age_Bonus * over_Age_Count
total_Performance_Bonus = performance_Bonus * performance_Count
total_Bonus = total_Over_Age_Bonus + total_Performance_Bonus

for key in terminated_Key_List:
    if key in company_Hr_Register:
        del company_Hr_Register[key]

for key in eligible_Bonus_Key_List:
    updated_key = key
    single_dictionary = {}
    single_dictionary['name'] = company_Hr_Register[key]['name']
    updated_Company_Hr_Register[updated_key] = single_dictionary

print(f"Total Employees = {total_Count}")
print(f"Total Bonus Amount = {total_Bonus}")
print(f"Updated Company HR Register = {updated_Company_Hr_Register}")




#Done
