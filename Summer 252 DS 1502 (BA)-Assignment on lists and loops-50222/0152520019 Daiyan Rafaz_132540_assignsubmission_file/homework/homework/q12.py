rich_=int(input("Enter the number of rich people:"))
poor_=int(input("Enter the number of poor people:"))

if rich_>poor_:
 print("Do not steal")
elif poor_>rich_:
 if poor_%4==0 and rich_%3==0:
  print("Steal")
else:
  print("Do not steal")