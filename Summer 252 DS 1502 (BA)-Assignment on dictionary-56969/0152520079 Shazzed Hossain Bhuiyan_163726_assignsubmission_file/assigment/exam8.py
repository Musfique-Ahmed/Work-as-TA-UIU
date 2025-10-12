clr = {'c1': 'Red', 'c2': 'Green', 'c3': 'Blue', 'c4': 'Orange'}

print(clr['c2'])

out = {}
for k, v in clr.items():
    if v[0].lower() in "aeiou":
        out[k] = v
print(out)