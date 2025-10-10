hours=list(map(int,input("Hours Worked: ").split()))
wage=list(map(int,input("Hourly Wage: ").split()))
for i in range(len(hours)):
    if hours[i]<=40:
        salary=hours[i]*wage[i]
    else:
        regular_pay=40*wage[i]
        overtime_hours=hours[i]-40
        overtime_pay=overtime_hours*wage[i]*1.5
        salary=regular_pay+overtime_pay
    print(f"Employee {i+1}:{int(salary)} BDT")