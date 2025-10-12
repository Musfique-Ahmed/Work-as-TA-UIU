string = input("Enter a string: ")
string = string.lower()

my_Dictionary = {}

def count_st(dictionary, string):
    for i in range(len(string)):
        count_ch = 0
        for j in range(len(string)):
            if string[i] == string[j]:
                count_ch += 1
        dictionary[string[i]] = count_ch
    return dictionary

frequency_Dictionary = count_st(my_Dictionary, string)

print(frequency_Dictionary)


#Done