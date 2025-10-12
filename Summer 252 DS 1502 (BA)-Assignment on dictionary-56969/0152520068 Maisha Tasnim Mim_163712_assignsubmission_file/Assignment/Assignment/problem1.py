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


def dictionary(movie):
    for k,v in movie.items():
        print(f"{k}: {v}")
dictionary(hero)
print()
dictionary(pet)