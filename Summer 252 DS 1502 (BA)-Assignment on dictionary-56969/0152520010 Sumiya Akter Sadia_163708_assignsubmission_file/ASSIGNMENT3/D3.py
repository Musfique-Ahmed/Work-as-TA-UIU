def check_key(d,key):
    if key in d:
        return True
    else:
        return False
marvel={
    "Iron man":"Tony Stark",
    "Captain America":"Steve Rogers",
    "Thor":"God of Thunder",
    "Hulk":"Bruce Wanner"
}
print(f"Does 'Thor' exist? {check_key(marvel,"Thor")} ")
print(f"Does 'Loki' exist? {check_key(marvel,"Loki")} ")