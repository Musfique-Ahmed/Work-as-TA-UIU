runs_scored=float(input("Enter the runs scored:"))
overs_finished=float(input("Enter the number of overs finished:"))
target= float(input("Enter the target runs to chase:"))

total_overs = 20
run_rate = runs_scored / overs_finished
remaining_overs = total_overs - overs_finished
estimated_score = runs_scored + run_rate * remaining_overs

if estimated_score>target:
 print("Might win")
else:
 print("Might lose")