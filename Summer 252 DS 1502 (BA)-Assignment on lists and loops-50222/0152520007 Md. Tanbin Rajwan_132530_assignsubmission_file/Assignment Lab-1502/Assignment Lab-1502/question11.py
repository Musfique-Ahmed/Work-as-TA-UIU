numbers=int(input())
reverse=0
while numbers>0:
    last_digit=numbers%10
    reverse=reverse*10+last_digit
    numbers=numbers//10

print(reverse)