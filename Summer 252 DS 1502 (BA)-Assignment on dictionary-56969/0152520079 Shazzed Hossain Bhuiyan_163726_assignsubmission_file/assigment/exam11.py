d = {'a': 3, 'c': 1, 'b': 2}

print(dict(sorted(d.items())))
print(dict(sorted(d.items(), key=lambda x: x[1])))