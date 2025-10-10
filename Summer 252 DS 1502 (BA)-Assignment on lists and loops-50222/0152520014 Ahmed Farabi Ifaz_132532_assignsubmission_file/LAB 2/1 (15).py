hours_worked = list(map(int , input().split()))
hourly_wages = list(map(int , input().split()))

for i in range(len(hours_worked)):
    hours = hours_worked[i]
    wage = hourly_wages[i]

    if hours <= 40:
        total_salary = hours * wage
    else:
        regular_pay = 40 * wage
        overtime_hours = hours - 40
        overtime_pay = overtime_hours * wage * 1.5
        total_salary = regular_pay + overtime_pay
    print(f"Employee{i + 1}:{int(total_salary)}BDT")
