jersey_numbers_list = list(map(int, input("Enter all of your team jersey numbers: ").split()))

duplicate_jersey_numbers_list = []

if len(jersey_numbers_list) > 0:

    #"for" loop using for count index of jersey number list and check whether index number same or not
    for d1 in range(len(jersey_numbers_list)):
        for d2 in range(len(jersey_numbers_list)):

            #Check condition whether index number same
            if d1 == d2:
                continue
            else:
                if jersey_numbers_list[d1] == jersey_numbers_list[d2]:
                    if jersey_numbers_list[d1] not in duplicate_jersey_numbers_list:
                        duplicate_jersey_numbers_list.append(jersey_numbers_list[d1])
                    else:
                        pass
                else:
                    pass
    if len(duplicate_jersey_numbers_list) > 0:
        print("Duplicate jersey numbers:", end=" ")

        #"for" loop using for output all of the element exist in duplicate jersey number list through iteration
        for i in range(len(duplicate_jersey_numbers_list)):
            print(duplicate_jersey_numbers_list[i], end=" ")
    else:
        print("No duplicates")
else:
    print("Your team has no players.")

#Done