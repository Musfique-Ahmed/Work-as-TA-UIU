dict={
    "Harry":"Gry",
    "Dobby":None,
    "Nearly Headless Nick":"Gryffindor",
    "Snape":"Slytherin",
    "Cedric":"Hufflepuff",
    "Peeves the Poltergeist":None
}
final={}
for key ,value in dict.items():
    if value is not None:
        final[key]=value
print(final)
