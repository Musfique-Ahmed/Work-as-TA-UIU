hours = list(map(float, input().split()))
wages = list(map(float, input().split()))

for i in range(len(hours)):
    h = hours[i]
    wage = wages[i]
    if h <= 40:
        salary = h * wage
    else:
        overtime = h - 40
        salary = 40 * wage + overtime * wage * 1.5
    print(salary)
