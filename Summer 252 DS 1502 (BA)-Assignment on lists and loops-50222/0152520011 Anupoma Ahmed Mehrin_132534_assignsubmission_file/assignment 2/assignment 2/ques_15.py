hours_input = input("Hours Worked: ").split()
wage_input = input("Hourly Wage: ").split()

i = 0
while i < len(hours_input):
    hours_input[i] = int(hours_input[i])
    i += 1

j = 0
while j < len(wage_input):
    wage_input[j] = int(wage_input[j])
    j += 1

index = 0
while index < len(hours_input):
    hours = hours_input[index]
    wage = wage_input[index]

    if hours <= 40:
        salary = hours * wage
    else:
        overtime_hours = hours - 40
        salary = (40 * wage) + (overtime_hours * wage * 1.5)

    print(f"Employee {index + 1}: {int(salary)} BDT")
    index += 1
