
time_in_second = list(map(int, input("Enter the players finish time: ").split()))

time_in_second_copy_1 = time_in_second.copy()

duplicate_values = []

fst_position_index = []

if len(time_in_second) >= 3 :

    for f in range(len(time_in_second)):
        for s in range(len(time_in_second)):

            if f == s:

                pass

            else:

                if time_in_second[f] == time_in_second[s]:

                    if time_in_second[f] not in duplicate_values:

                        duplicate_values.append(time_in_second[f])

                    else:

                        pass

                else:

                    pass

    for rt in range(len(time_in_second)):
        for rd in range(len(duplicate_values)):

            if duplicate_values[rd] in time_in_second:

                time_in_second.remove(duplicate_values[rd])
    
    if len(time_in_second) >= 3 :

        copy_time_in_second = time_in_second.copy()

        copy_time_in_second.sort()

        for three in range(3):
            for all in range(len(time_in_second_copy_1)):

                if copy_time_in_second[three] == time_in_second_copy_1[all]:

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