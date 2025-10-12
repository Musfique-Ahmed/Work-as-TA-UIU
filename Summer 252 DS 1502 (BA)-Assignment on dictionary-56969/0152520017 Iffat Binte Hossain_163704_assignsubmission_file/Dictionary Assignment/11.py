sample_dict = {'apple': 5, 
               'banana': 2, 
               'orange': 3, 
               'grape': 4
}


sortedbykey = dict(sorted(sample_dict.items()))
print("Sorted by Key:", sortedbykey)

sortedbyvalue = dict(sorted(sample_dict.items(), key=lambda item: item[1]))
print("Sorted by Value:", sortedbyvalue)