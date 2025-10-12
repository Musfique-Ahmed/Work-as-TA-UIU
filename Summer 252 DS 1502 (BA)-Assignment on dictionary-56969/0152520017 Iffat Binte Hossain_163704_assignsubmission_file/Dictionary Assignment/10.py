friends_dict = {
    "Rachel Green": [25, "Fashion Designer"],
    "Ross Geller": [27, "Paleontologist"],
    "Monica Geller": [26, "Chef"],
    "Chandler Bing": [28, "Statistical Analyst"],
    "Joey Tribbiani": [29, "Actor"],
    "Phoebe Buffay": [26, "Musician"]
}

listoffriends = []

for characters, details in friends_dict.items():
    list = [characters] + details
    listoffriends.append(list)
for people in listoffriends:
    print(people)

