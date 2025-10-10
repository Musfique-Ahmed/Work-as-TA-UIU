jersery_number=list(map(int,(input("here are numbers:").split())))
dekhsi_already=[]
duplicate=[]
for i in jersery_number:
    if i==dekhsi_already:
        duplicate.append(i)
    else:
        dekhsi_already.append(i)
    
