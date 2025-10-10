#problem 15
hours_worked = list(map(float, input("Enter the hours of working: ").split()))
hourly_wages = list(map(float, input("Enter the hourly wages: ").split()))
Employee = 1


for i in range(len(hours_worked)):
    if hours_worked[i] <= 40:
        salary = hours_worked[i] * hourly_wages[i]
    else:
        salary = 40 * hourly_wages[i] + (hours_worked[i]-40) * hourly_wages[i] * 1.5
    print("Employee", Employee, ": ",int(salary), "BDT")
    Employee += 1