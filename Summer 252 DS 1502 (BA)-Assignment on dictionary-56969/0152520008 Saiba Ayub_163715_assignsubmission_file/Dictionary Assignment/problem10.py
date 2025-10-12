friends_dict = { 
    "Rachel Green": [25, "Fashion Designer"], 
    "Ross Geller": [27, "Paleontologist"], 
    "Monica Geller": [26, "Chef"], 
    "Chandler Bing": [28, "Statistical Analyst"], 
    "Joey Tribbiani": [29, "Actor"], 
    "Phoebe Buffay": [26, "Musician"] 
} 

friends_list = []

for k,v in friends_dict.items():
    tempo_list = [k]+v
    friends_list.append(tempo_list)

print(friends_list)