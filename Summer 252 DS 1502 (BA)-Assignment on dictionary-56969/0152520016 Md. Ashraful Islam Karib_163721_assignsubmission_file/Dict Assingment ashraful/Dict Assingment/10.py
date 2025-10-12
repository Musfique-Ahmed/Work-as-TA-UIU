friends_dict = {
"Rachel Green": [25, "Fashion Designer"],
"Ross Geller": [27, "Paleontologist"],
"Monica Geller": [26, "Chef"],
"Chandler Bing": [28, "Statistical Analyst"],
"Joey Tribbiani": [29, "Actor"],
"Phoebe Buffay": [26, "Musician"]
}
friends_list=[]
list_er_vitor_list=[]
for key,value in friends_dict.items():
    value.insert(0,key)
    list_er_vitor_list.append(value)
print(list_er_vitor_list)
