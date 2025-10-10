user_input=list(map(int,(input("give two numbers:").split())))
for i in range(1,(min(user_input))+1):
    if user_input[0]%i==0 and user_input[1]%i==0:
        gcd=i
lcm=(user_input[0]*user_input[1])//gcd
print("here GCD is:",gcd)
print("here LCM is:",lcm)
