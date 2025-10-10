hours = list(map(int, input("Hours Worked: ").split()))
wages = list(map(int, input("Hourly Wage: ").split()))
for i in range(len(hours)):
    h = hours[i]
    w = wages[i]

    if h <= 40:   
        salary = h * w
    else:         
        regular = 40 * w
        overtime = (h - 40) * (w * 3 // 2)    
        salary = regular + overtime

    print("Employee " + str(i+1) + ": " + str(salary) + " BDT")
