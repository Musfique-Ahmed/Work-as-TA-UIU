time_in_second = list(map(int, input("Enter the players finish time: ").split()))
time_in_second_copy_1 = time_in_second.copy()


duplicate_values = []
fst_position_index = []
if len(time_in_second) >= 3 :

    #"for" loop using for find the duplicate number and store to a list through iteration
    for f in range(len(time_in_second)):
        for s in range(len(time_in_second)):
            if f == s:
                pass
            else:
                #Check condition whether same value is found
                if time_in_second[f] == time_in_second[s]:

                    #Check condition whether value is not exist in duplicate values list
                    if time_in_second[f] not in duplicate_values:

                        #Using "append" function to insert value to duplicate values list
                        duplicate_values.append(time_in_second[f])
                    else:
                        pass
                else:
                    pass

    #"for" loop using for remove all duplicate value from user typed time in second list through iteration
    for rt in range(len(time_in_second)):
        for rd in range(len(duplicate_values)):
            if duplicate_values[rd] in time_in_second:
                time_in_second.remove(duplicate_values[rd])
    
    #Check condition whether no duplicate value from user typed time in second list participant number more then or equal to 3
    if len(time_in_second) >= 3 :
        copy_time_in_second = time_in_second.copy()
        copy_time_in_second.sort()

        #"for" loop using for store all 3 first postion in a list through iteration
        for three in range(3):
            for all in range(len(time_in_second_copy_1)):
                if copy_time_in_second[three] == time_in_second_copy_1[all]:
                    index = time_in_second_copy_1.index(time_in_second_copy_1[all])
                    fst_position_index.append(index)
                else:
                    pass
        print(f"First Place: {fst_position_index[0]}")
        print(f"Second Place: {fst_position_index[1]}")
        print(f"Third Place: {fst_position_index[2]}")             
    else:
        print("Participant finished the race not at the same time less then 3.")
else:
    print("Sorry! Less then 3 participants.")

#Done