n = int(input("Enter your numbers:"))   
rev = 0            
s = str(n)

for i in range(len(s)):
    digit = n % 10             
    rev = rev * 10 + digit     
    n //= 10                   

print(rev)
