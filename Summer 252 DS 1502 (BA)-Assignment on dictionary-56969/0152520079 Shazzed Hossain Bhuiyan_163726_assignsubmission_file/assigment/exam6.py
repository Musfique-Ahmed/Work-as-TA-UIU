name ={'harry':'gryffindor','dolores':
       None,'luna':'ravenclaw','neville':'gryffindor','severus':None}
new_name = {}
for k,v in name.items():
    if v != None:
        new_name[k] = v
print(new_name)