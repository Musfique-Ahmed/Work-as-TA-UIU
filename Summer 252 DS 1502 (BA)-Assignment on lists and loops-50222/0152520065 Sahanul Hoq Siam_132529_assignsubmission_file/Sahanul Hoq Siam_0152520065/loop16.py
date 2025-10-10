time_in_second=list(map(int,input("enter the player finish time:").split()))
time_in_second_copy_1=time_in_second.copy()

duplicate_values=[]
first_position_index=[]
if len(time_in_second)>=3:


    for i in range(len(time_in_second)):
        for a in range(len(time_in_second)):
            if i== a:
                pass
            else:
                if time_in_second[i]==time_in_second[a]:
                 duplicate_values.append(time_in_second[i])
                else:
                    pass
        else:
            pass
    for st in range(len(time_in_second)):
        for sd in range(len(duplicate_values)):
            if duplicate_values[sd] in time_in_second:
                time_in_second.remove(duplicate_value)
    if len(time_in_second)>=3:
        copy_time_in_second=time_in_second.copy()
        copy_time_in_second.sort()
        for three in range(3):
            for all in range(len(time_in_second_copy_1)):
                if copy_time_in_second[three]==time_in_second_copy_1[all]:
                    index=time_in_second_copy_1.index(time_in_second[all])
                    first_position_index.append(index)
                else:
                    pass
        print(f"1st place:{first_position_index[0]}")
        print(f"2nd place:{first_position_index[1]}")
        print(f"3rd place:{first_position_index[2]}") 
    else:
         print("participants finish the race but not on same time3.")
else:
    print("sorry!less then 3 participants.")






            