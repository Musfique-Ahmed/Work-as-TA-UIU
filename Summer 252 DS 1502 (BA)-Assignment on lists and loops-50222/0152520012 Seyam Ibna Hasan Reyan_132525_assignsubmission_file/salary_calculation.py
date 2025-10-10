hours = list(map(float, input().split()))
wages = list(map(float, input().split()))

for i in range(len(hours)):
    if hours[i] <= 40:
        salary = hours[i] * wages[i]
    else:
        overtime = hours[i] - 40
        salary = 40 * wages[i] + overtime * wages[i] * 1.5
    print("Employee {}: {} BDT".format(i+1, int(salary)))
