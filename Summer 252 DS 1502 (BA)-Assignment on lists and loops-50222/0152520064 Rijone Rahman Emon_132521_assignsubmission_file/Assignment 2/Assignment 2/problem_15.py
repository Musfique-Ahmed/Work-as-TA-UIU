working_hours_list = list(map(int, input("Enter employees working hours: ").split()))
working_wage_list = list(map(int, input("Enter employees working wage: ").split()))


total_wage_list = []

#Check condition whether working hours list and working wage list lenth greater then 0
if len(working_hours_list) > 0 < len(working_wage_list):
    #"for" loop using for select same index through iteration
    for wh in range(len(working_hours_list)):
        for ww in range(len(working_wage_list)):
            #Check condition whether both index are same
            if wh == ww:

                #Check condition whether working hours greater then regular working hour
                if working_hours_list[wh] > 40:
                    wage_with_overtime = working_wage_list[ww] * 1.5
                    wage_without_overtime = working_wage_list[ww]
                    extra_working_hours = working_hours_list[wh] - 40
                    regular_working_hours = 40
                    overtime_wage = extra_working_hours * wage_with_overtime
                    regular_wage = regular_working_hours * wage_without_overtime
                    total_wage = overtime_wage + regular_wage
                    total_wage_list.append(float(total_wage))


                #Check condition whether working hours lower then or equal to regular working hour
                elif working_hours_list[wh] <= 40:
                    wage_without_overtime = working_wage_list[ww]
                    regular_working_hours = working_hours_list[wh]
                    regular_wage = regular_working_hours * wage_without_overtime
                    total_wage = regular_wage
                    total_wage_list.append(float(total_wage))
    for i in range(1, len(total_wage_list)+1, 1):
        print(f"Employee {i}: {total_wage_list[i-1]} BDT")
else:

    #Check condition whether working hours list and working wage list lenth both are lower then or equal to 0
    if len(working_hours_list) <= 0 >= len(working_wage_list):
        print("No working hours entered.")
        print("No working wage entered.")

    #Check condition whether working hours list lenth lower then or equal to 0
    elif len(working_hours_list) <= 0:
        print("No working hours entered.")
    
    #Check condition whether working wage list lenth lower then or equal to 0
    elif len(working_wage_list) <= 0:
        print("No working wage entered.")

#Done



