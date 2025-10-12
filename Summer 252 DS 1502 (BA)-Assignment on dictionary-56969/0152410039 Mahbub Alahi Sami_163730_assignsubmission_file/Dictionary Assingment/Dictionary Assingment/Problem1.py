marvel_characters = {
    "Iron Man": "Tony Stark",
    "Captain America": "Steve Rogers",
    "Thor": "God of Thunder",
    "Hulk": "Bruce Banner"
}

print("Iterating over Marvel characters:")
for hero, identity in marvel_characters.items():
    print(f"{hero}: {identity}")
print()

pokemon_types = {
    "Pikachu": "Electric",
    "Charmander": "Fire",
    "Squirtle": "Water",
    "Bulbasaur": "Grass/Poison"
}

print("Iterating over Pokémon types:")
for pokemon, type_name in pokemon_types.items():
    print(f"{pokemon}: {type_name}")