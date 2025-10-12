universes = {
"Earth-616": {"hero": "Spider-Man", "score": 89, "challenges": {"combat": 45, "strategy": 44}},  
"Earth-199999": {"hero": "Iron Man", "score": 95, "challenges": {"combat": 50, "strategy": 45}}, 
"Earth-1610": {"hero": "Miles Morales", "score": 78, "challenges": {"combat": 38, "strategy": 40}}, 
"Earth-928": {"hero": "Spider-Man 2099", "score": 92, "challenges": {"combat": 48, "strategy": 44}}, 
"Earth-TRN123": {"hero": "Deadpool", "score": 85, "challenges": {"combat": 43, "strategy": 42}} 
}
for u, data in universes.items():
    data['overall_rating'] = data['score'] + data['challenges']['combat'] + data['challenges']['strategy']
ranked = sorted(universes.items(), key=lambda x: x[1]['overall_rating'], reverse=True)
print("Hero Rankings:")
for i, (u, d) in enumerate(ranked, 1):
    print(i, d['hero'], "(", u, ")", "-", d['overall_rating'])
avg_combat = sum(data['challenges']['combat'] for data in universes.values()) / len(universes)
print("Average Combat Score:", avg_combat)
highest = max(universes.items(), key=lambda x: x[1]['challenges']['strategy'])
print("Highest Strategy Score:", highest[1]['hero'], "(", highest[0], ")", "-", highest[1]['challenges']['strategy'])
print("Updated Universes:", universes)
