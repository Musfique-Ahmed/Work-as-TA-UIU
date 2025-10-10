hours = list(map(int, input("Hours Worked: ").split()))
wages = list(map(int, input("Hourly Wage: ").split()))
for i in range(len(hours)):
    if hours[i] <= 40:
        salary = hours[i]*wages[i]
    else:
        salary = 40*wages[i] + (hours[i]-40)*1.5*wages[i]
    print(f"Employee {i+1}: {int(salary)} BDT")
