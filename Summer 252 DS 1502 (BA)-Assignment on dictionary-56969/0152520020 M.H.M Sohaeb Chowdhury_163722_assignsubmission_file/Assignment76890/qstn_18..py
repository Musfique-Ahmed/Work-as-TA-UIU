universes = {
    "Earth-616": {"hero": "Spider-Man", "score": 89, "challenges": {"combat": 45, "strategy": 44}},
    "Earth-199999": {"hero": "Iron Man", "score": 95, "challenges": {"combat": 50, "strategy": 45}},
    "Earth-1610": {"hero": "Miles Morales", "score": 78, "challenges": {"combat": 38, "strategy": 40}},
    "Earth-928": {"hero": "Spider-Man 2099", "score": 92, "challenges": {"combat": 48, "strategy": 44}},
    "Earth-TRN123": {"hero": "Deadpool", "score": 85, "challenges": {"combat": 43, "strategy": 42}}
}

for universe, data in universes.items():
    overall = data["score"] + data["challenges"]["combat"] + data["challenges"]["strategy"]
    data["overall_rating"] = overall

ranked = sorted(universes.items(), key=lambda x: x[1]["overall_rating"], reverse=True)

print("Hero Rankings (by total score):")
for i, (uni, data) in enumerate(ranked, 1):
    print(f"{i}. {data['hero']} ({uni}) - {data['overall_rating']}")

average_combat = sum(data["challenges"]["combat"] for data in universes.values()) / len(universes)

highest_strategy = max(universes.items(), key=lambda x: x[1]["challenges"]["strategy"])
highest_strategy_hero = highest_strategy[1]["hero"]
highest_strategy_universe = highest_strategy[0]

print(f"\nAverage Combat Score of all universes: {average_combat:.2f}")
print(f"Highest Strategy Score: {highest_strategy_hero} ({highest_strategy_universe})")


