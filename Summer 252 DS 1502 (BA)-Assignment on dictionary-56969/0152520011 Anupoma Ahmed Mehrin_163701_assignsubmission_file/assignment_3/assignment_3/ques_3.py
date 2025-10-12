
def check_key(d, key):
    return key in d
marvel = {
    "Iron Man": "Tony Stark",
    "Captain America": "Steve Rogers",
    "Thor": "God of Thunder",
    "Hulk": "Bruce Banner"
}

print("Does 'Thor' exist?", check_key(marvel, "Thor"))   
print("Does 'Loki' exist?", check_key(marvel, "Loki"))   
