universes = {
    "Earth-616": {"hero": "Spider-Man", "score": 89, "challenges": {"combat": 45, "strategy": 44}},
    "Earth-199999": {"hero": "Iron Man", "score": 95, "challenges": {"combat": 50, "strategy": 45}},
    "Earth-1610": {"hero": "Miles Morales", "score": 78, "challenges": {"combat": 38, "strategy": 40}},
    "Earth-928": {"hero": "Spider-Man 2099", "score": 92, "challenges": {"combat": 48, "strategy": 44}},
    "Earth-TRN123": {"hero": "Deadpool", "score": 85, "challenges": {"combat": 43, "strategy": 42}}
}

rankings = []
for uni, data in universes.items():
    total_score = data['score'] + data['challenges']['combat'] + data['challenges']['strategy']
    data['overall_rating'] = total_score
    rankings.append((total_score, data['hero'], uni))

rankings.sort(reverse=True)

print("Hero Rankings (by total score):")
for idx, (total, hero, uni) in enumerate(rankings, 1):
    print(f"{idx}. {hero} ({uni}) - {total}")

total_combat = sum(data['challenges']['combat'] for data in universes.values())
avg_combat = total_combat / len(universes)
print("\nAverage Combat Score:", round(avg_combat, 1))

highest_strategy = max(universes.items(), key=lambda x: x[1]['challenges']['strategy'])
hero_name = highest_strategy[1]['hero']
universe_name = highest_strategy[0]
strategy_score = highest_strategy[1]['challenges']['strategy']
print("\nHighest Strategy Score:")
print(f"{hero_name} ({universe_name}) - {strategy_score}")

print("\nUpdated Universes with Overall Ratings:")
for uni, data in universes.items():
    print(f"{uni}: {data}")
