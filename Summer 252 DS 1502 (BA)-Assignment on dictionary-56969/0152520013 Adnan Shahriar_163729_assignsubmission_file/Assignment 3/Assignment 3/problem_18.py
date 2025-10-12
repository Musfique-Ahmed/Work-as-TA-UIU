universes_Dictionary = { 
"Earth-616":    {"hero": "Spider-Man",      "score": 89, "challenges": {"combat": 45, "strategy": 44}},  
"Earth-199999": {"hero": "Iron Man",        "score": 95, "challenges": {"combat": 50, "strategy": 45}}, 
"Earth-1610":   {"hero": "Miles Morales",   "score": 78, "challenges": {"combat": 38, "strategy": 40}}, 
"Earth-928":    {"hero": "Spider-Man 2099", "score": 92, "challenges": {"combat": 48, "strategy": 44}}, 
"Earth-TRN123": {"hero": "Deadpool",        "score": 85, "challenges": {"combat": 43, "strategy": 42}} 
}


total_Scrore_Dictionary = {}

for key, value in universes_Dictionary.items():
    total_Value = universes_Dictionary[key]['score'] + universes_Dictionary[key]['challenges']['combat'] + universes_Dictionary[key]['challenges']['strategy']
    total_Scrore_Dictionary[key] = total_Value

sorted_Total_Score_Dictionary = dict(sorted(total_Scrore_Dictionary.items(), key = lambda x : x[1], reverse = True ))

total_Combat = 0
combat_Count = 0

for key, value in universes_Dictionary.items():
    total_Combat += universes_Dictionary[key]['challenges']['combat']
    combat_Count += 1

combat_Average = total_Combat / combat_Count

sorted_Highest_Strategy_Score_Dictionary = dict(sorted(universes_Dictionary.items(), key = lambda x : x[1]['challenges']['strategy'], reverse = True))

for i in range(1, len(sorted_Highest_Strategy_Score_Dictionary)):
    sorted_Highest_Strategy_Score_Dictionary.popitem()

for key, value in total_Scrore_Dictionary.items():
    universes_Dictionary[key]['overall_rating'] = value





print(f"Hero Rankings (by total score):")
for key, value in sorted_Total_Score_Dictionary.items():
    print(f"{universes_Dictionary[key]['hero']} ({key}) - {value} ")
print(f"Average Combat Score: {combat_Average}")
print(f"Highest Strategy Score:")
for key, value in sorted_Highest_Strategy_Score_Dictionary.items():
    print(f"{sorted_Highest_Strategy_Score_Dictionary[key]['hero']} ({key}) - {sorted_Highest_Strategy_Score_Dictionary[key]['challenges']['strategy']}")
print(f"Updated Universe with Overall Ratings:\n {universes_Dictionary}")



#Done