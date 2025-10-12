hero={
    "Iron Man": "Tony Stark",
    "Captain America": "Steve Rogers",
    "Thor": "God of Thunder",
    "Hulk": "Bruce Banner"
}
pet={
    "Pikachu": "Electric",
    "Charmander": "Fire",
    "Squirtle": "Water",
    "Bulbasaur": "Grass/Poison"
}
def dictionary(data):
    for key, value in data.items():
        print(f"{key}: {value}")
dictionary(hero)
print()
dictionary(pet)

           
