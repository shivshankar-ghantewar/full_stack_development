num2=4567
rev=0

while num2>0:
    rem=num2 % 10
    rev=rev*10 + rem 
    num2//=10
print(rev)