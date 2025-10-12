my_List = [ { 'character' : "Wednesday Addams", 'trait' : "Dark humor" }, 
            { 'character' : "Enid Sinclair",    'trait' : "Cheerful" }, 
            { 'character': "Thing",             'trait' : "Helpful" }, 
            { 'character' : "Xavier Thorpe",    'trait' : "Artistic"}
          ]

finded_Value_List = []

for i in range(len(my_List)):
    finded_Value_List.append(my_List[i]['character'])


print(finded_Value_List)

#Done