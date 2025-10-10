choice_=int(input("Enter your choice:"))
if choice_==1:
 circle_=float(input("Enter the radius:"))
 print("Area of the circle is",3.14*circle_**2,)

elif choice_==2:
 square_=float(input("Enter the sides:"))
 print("Area of the square is",square_**2,)

elif choice_==3:
 rectangle_A=float(input("Enter the length:"))
 rectangle_B=float(input("Enter the breadth:"))
 print("Area of the rectangle is",rectangle_A*rectangle_B,)

elif choice_==4:
 triangle_A=float(input("Enter the base:"))
 triangle_B=float(input("Enter the height:"))
 print("Area of the triangle is",1/2*triangle_A*triangle_B)

else:
 print("Invalid choices. Please choose between 1-4 \n Thank you")

 

 

