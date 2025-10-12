string = input("").lower()

characters= {}


for word in string:
    if word in characters:
        characters[word] += 1
    else:
        characters[word] = 1


print(characters)