def print_dictionary(d):
    for key, value in d.items():
        print(f"{key}: {value}")


heroes = {
    "Iron Man": "Tony Stark",
    "Captain America": "Steve Rogers",
    "Thor": "God of Thunder",
    "Hulk": "Bruce Banner"
}
print_dictionary(heroes)

print()  


pokemon_types = {
    "Pikachu": "Electric",
    "Charmander": "Fire",
    "Squirtle": "Water",
    "Bulbasaur": "Grass/Poison"
}
print_dictionary(pokemon_types)
