marks_=float(input("Enter your marks:"))

if 90<=marks_<=100:
 print("Grade A, Outstanding")
elif 86<=marks_<=89:
 print("Grade A-, Excellent")
elif 82<=marks_<=85:
 print("Grade B+, Very good")
elif 78<=marks_<=81:
 print("Grade B, Good")
elif 74<=marks_<=77:
 print("Grade B-, Above average")
elif 70<=marks_<=73:
 print("Grade C+, Average")
elif 66<=marks_<=69:
 print("Grade C, Below average")
elif 62<=marks_<=65:
 print("Grade C-,Poor")
elif 58<=marks_<=61:
 print("Grade D+, Very poor")
elif 55<=marks_<=57:
 print("Grade D, Pass")
elif marks_<55:
 print("Grade F, Fail")
else:
 print("Invalid marks")