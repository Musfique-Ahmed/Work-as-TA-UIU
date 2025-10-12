# The input dictionary
marvel = {
    "Iron Man": "Tony Stark",
    "Captain America": "Steve Rogers",
    "Thor": "God of Thunder",
    "Hulk": "Bruce Banner"
}

# Key to check
key_to_check = 'Thor'
print(f"Does '{key_to_check}' exist? {key_to_check in marvel}")

# Another key to check
key_to_check = 'Loki'
print(f"Does '{key_to_check}' exist? {key_to_check in marvel}")