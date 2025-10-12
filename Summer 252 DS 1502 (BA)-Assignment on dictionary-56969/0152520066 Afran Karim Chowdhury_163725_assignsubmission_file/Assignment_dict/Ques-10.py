new_list = []
friends_dict = {
"Rachel Green": [25, "Fashion Designer"],
"Ross Geller": [27, "Paleontologist"],
"Monica Geller": [26, "Chef"],
"Chandler Bing": [28, "Statistical Analyst"],
"Joey Tribbiani": [29, "Actor"],
"Phoebe Buffay": [26, "Musician"]
}
for name , data in friends_dict.items():
    new_list.append([name]+data )
print(new_list)