hours_worked = list(map(float, input("Enter hours worked for each employee separated by space: ").split()))
hourly_wages = list(map(float, input("Enter hourly wage for each employee separated by space: ").split()))

for hours, wage in zip(hours_worked, hourly_wages):
    if hours <= 40:
        total_salary = hours * wage
    else:
        regular_pay = 40 * wage
        overtime_pay = (hours - 40) * wage * 1.5
        total_salary = regular_pay + overtime_pay
    print(f"Total salary: {total_salary}")