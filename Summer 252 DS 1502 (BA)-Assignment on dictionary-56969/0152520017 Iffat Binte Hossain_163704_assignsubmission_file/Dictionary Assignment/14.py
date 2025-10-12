nesteDict = {
    'a': {'key': 3}, 
    'b': {'key': 1}, 
    'c':{'key': 2}
}


sorteDict = dict(sorted(nesteDict.items(), key=lambda     x : x [1]['key']))

print(sorteDict)
    