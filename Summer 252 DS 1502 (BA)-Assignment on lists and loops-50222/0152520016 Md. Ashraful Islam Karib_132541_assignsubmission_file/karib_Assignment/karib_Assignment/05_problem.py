user_input=list(map(int,(input("give two numbers:").split())))
if(user_input[1]>user_input[0]):
    for i in range(user_input[0],(user_input[1]+1),1):
        print(i**2,end=" ")
    print("END")
else:
    print("END")