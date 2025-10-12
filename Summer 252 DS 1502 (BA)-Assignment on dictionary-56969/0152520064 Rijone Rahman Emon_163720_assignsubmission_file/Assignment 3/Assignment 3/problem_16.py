uiu_Database = {
'Jake Peralta': {
'name': "Jake Peralta",
'major': "Detective Work",
'cgpa': 3.8,
'completed_credits': 120
},
'Amy Santiago': {
'name': "Amy Santiago",
'major': "Detective Work",
'cgpa': 4.0,
'completed_credits': 125
},
'Terry Jeffords': {
'name': "Terry Jeffords",
'major': "Administration",
'cgpa': 3.9,
'completed_credits': 110
},
'Rosa Diaz': {
'name': "Rosa Diaz",
'major': "Undercover Operations",
'cgpa': 3.85,
'completed_credits': 100
}
}

optimized_Database = {}

for key in uiu_Database:
    optimized_value_Dictionary = {}

    optimized_value_Dictionary['cgpa'] = uiu_Database[key]['cgpa']
    optimized_value_Dictionary['completed_credits'] = uiu_Database[key]['completed_credits']

    optimized_Database[uiu_Database[key]['name']] = optimized_value_Dictionary


sorted_Optimized_Database = dict(sorted(optimized_Database.items(), key = lambda x : x[1]['cgpa'], reverse=True))


print(f"Optimized Database = {sorted_Optimized_Database}")


#Done



