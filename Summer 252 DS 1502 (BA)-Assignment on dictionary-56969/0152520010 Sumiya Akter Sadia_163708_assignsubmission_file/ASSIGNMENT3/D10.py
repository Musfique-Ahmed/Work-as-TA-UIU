friends_dict = { 
    "Rachel Green": [25, "Fashion Designer"], 
    "Ross Geller": [27, "Paleontologist"], 
    "Monica Geller": [26, "Chef"], 
    "Chandler Bing": [28, "Statistical Analyst"], 
    "Joey Tribbiani": [29, "Actor"], 
    "Phoebe Buffay": [26, "Musician"]
}
friends_list=[]
for key,value in friends_dict.items():
    friends_list.append([key]+value)
print(friends_list)