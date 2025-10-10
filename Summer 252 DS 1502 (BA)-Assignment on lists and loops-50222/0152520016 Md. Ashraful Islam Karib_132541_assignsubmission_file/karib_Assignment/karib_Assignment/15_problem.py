hours_worked=list(map(int,(input('hours work:').split())))
hours_wage=list(map(int,(input('hours wage:').split())))
for i in hours_worked:
    for k in hours_wage:
        if i>40:
            overtime_salary=(i-40)*(k*1.5)
            salary=(i*k)+overtime_salary
            print(salary)
        else:
            print(i*k)