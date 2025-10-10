x=int(input())
number=[]
total=0
for b in range(1,x+1):   
      single_input=float(input(f"enter your number{x}:"))  
      number.append(single_input)
      for i in range(len(number)): 
            total+=number[i]  
            average=total/x 
print("Average:",average)
