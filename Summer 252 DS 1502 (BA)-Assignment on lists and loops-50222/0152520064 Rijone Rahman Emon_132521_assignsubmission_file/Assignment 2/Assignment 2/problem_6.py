first_number = int(input("Enter your first number: "))
second_number = int(input("Enter your second number: "))


divisor_of_first_number_list = []
multiple_of_first_number_list = []

#Divisor of first number
for df in range(1, first_number+1, 1):
    if first_number%df == 0 :
        divisor_of_first_number_list.append(df)
    else:
        pass

#Multiple of first number
for mf in range(1, second_number+1, 1):
    mfws = first_number*mf
    multiple_of_first_number_list.append(mfws)




divisor_of_second_number_list = []
multiple_of_second_number_list = []

#Divisor of second number
for ds in range(1, second_number+1, 1):
    if second_number%ds == 0 :
        divisor_of_second_number_list.append(ds)
    else:
        pass

#Multiple of second number
for ms in range(1, first_number+1, 1):
    mswf = second_number*ms
    multiple_of_second_number_list.append(mswf)




common_divisor_of_first_and_second_number_list = []
common_multiple_of_first_and_second_number_list = []

#Common divisor of first and second number
for cdfi in range(len(divisor_of_first_number_list)):
    for cdsi in range(len(divisor_of_second_number_list)):
        if divisor_of_first_number_list[cdfi] == divisor_of_second_number_list[cdsi]:
            common_divisor_of_first_and_second_number_list.append(divisor_of_first_number_list[cdfi])
        else:
            pass

#Common multiple of first and second number
for cmfi in range(len(multiple_of_first_number_list)):
    for cmsi in range(len(multiple_of_second_number_list)):
        if multiple_of_first_number_list[cmfi] == multiple_of_second_number_list[cmsi]:
            common_multiple_of_first_and_second_number_list.append(multiple_of_first_number_list[cmfi])
        else:
            pass



greatest_common_divisor = max(common_divisor_of_first_and_second_number_list)
lowest_common_multiple = min(common_multiple_of_first_and_second_number_list)


print("GCD:", greatest_common_divisor)
print("LCM:", lowest_common_multiple)


#Done