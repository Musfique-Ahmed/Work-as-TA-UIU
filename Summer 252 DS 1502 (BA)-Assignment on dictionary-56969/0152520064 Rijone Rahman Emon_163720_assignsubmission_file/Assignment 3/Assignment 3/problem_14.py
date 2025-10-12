nested_Dictionary = { 'a' : { 'key' : 3 }, 'b' : { 'key' : 1 }, 'c' : { 'key' : 2 } }

sorted_Nested_Dictionary = dict(sorted(nested_Dictionary.items(), key = lambda x : x[1]['key']))

print(sorted_Nested_Dictionary)


#Done