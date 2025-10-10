num=int(input())
original_num = str(num)
num_int = num
rev = ""

while num_int > 0:
    digit = num_int %10
    rev += str(digit)
    num_int = num_int //10

if num == 0:
    rev = "0"
else:
    rev = rev.zfill(len(original_num))
    
print(rev)