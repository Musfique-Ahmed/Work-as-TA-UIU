hours = list(map(int, input("Hours Worked: ").split()))
wages = list(map(int, input("Hourly Wage: ").split()))

i = 0
while i < len(hours): 
    h = hours[i]
    w = wages[i]

    if h <= 40:
        salary = h * w
    else:
        overtime = h - 40
        salary = (40 * w) + (overtime * (1.5 * w))

    print("Employee", i + 1, ":", int(salary), "BDT")
    i += 1
