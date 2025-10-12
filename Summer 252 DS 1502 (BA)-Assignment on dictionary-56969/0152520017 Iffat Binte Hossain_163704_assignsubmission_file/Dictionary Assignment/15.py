listoftuple = [('Rabbit', 7), ('Elephant', 15), ('Squirrel', 3), ('Cat', 9), ('Dog', 12)]
dictt = {}


for i in listoftuple:
    dictt[i[0]] = i[1]

sorteDict = dict(sorted(dictt.items(),key=lambda x: x[1],reverse='true'))

print(dictt)
print(sorteDict)