name_=str(input("Enter employee name:"))
work_hours=int(input("Enter the work hours:"))
work_years=int(input("Enter years of work:"))
tasks_given=int(input("Enter the tasks given:"))
tasks_done=int(input("Enter tasks done:"))

if work_hours>20:
 if work_years>=2:
  if 0.5<=tasks_done/tasks_given<=0.69:
   print(name_,("is eligible for the Bronze bonus"))
  elif 0.70<=tasks_done/tasks_given<=0.89:
   print(name_,("is eligible for the Silver bonus"))
  elif 0.90<=tasks_done/tasks_given<1:
   print(name_,("is eligible for the Gold bonus"))
  elif work_hours>20 and work_years>=2:
   print(name_,("is eligible for the normal bonus"))
else:
 print(name_,"is not eligible for a bonus")