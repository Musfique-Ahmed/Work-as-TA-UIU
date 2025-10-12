my_dictlist1 = [ {"character": "Wednesday Addams", "trait":
"Dark humor"},
{"character": "Enid Sinclair", "trait":
"Cheerful"},
{"character": "Thing", "trait": "Helpful"},
{"character": "Xavier Thorpe", "trait": "Artistic"}
]
key = "character"
desired_list = []
for i in my_dictlist1 :
    
      desired_list.append(i[key]) 
print(desired_list)
my_dictlist2 = [
{"character": "Eleven", "power": "Telekinesis"},
{"character": "Mike Wheeler", "power":
"Loyalty"},
{"character": "Will Byers", "power": "Survival"},
{"character": "Max Mayfield", "power":
"Bravery"}
]

key = "power"
desired_list2 = []
for i in my_dictlist2 :
    desired_list2.append(i[key]) 
print(desired_list2)
