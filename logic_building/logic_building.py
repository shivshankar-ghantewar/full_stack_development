# check number even or odd
num=20
if num%2==0:
    print("even")
else:
    print("odd")    

# even or odd : user input
a=int(input("enter a number"))
if a%2==0:
    print("even")
else:
    print("odd")

# Swap two numbers using third variables 
a=10 
print("a before swapping:",a)
b=20
print("b before swapping :",b) 
c=a
a=b
b=c
print("a after swapping:",a)
print("b after swapping:",b) 

#  Swap two numbers without using third variables. 
a=int(input("enter a: "))
b=int(input("enter b: "))
a=a+b
b=a-b
a=a-b

print("swapped a=",a)
print("swapped b=",b)

#  Count the digits of this number 768547
num1=768547
count=0
while num1>0:
    num1 //= 10   
    count+=1
print(count)    

#  reverse a number
num2=4567
rev=0

while num2>0:
    rem=num2 % 10
    rev=rev*10 + rem 
    num2//=10
print(rev)

#  Print the sum of digits of numbers 5874979
num3=5874979
sum=0
while num3>0:
    rem=num3%10
    sum=sum+rem
    num3//=10
print(sum)


# find the second largest unique element  in list
numbers=[12,45,23,67,45,89,67,34]
newlist=[]
for i in numbers:
    if i not in newlist:
        newlist.append(i)

max=newlist[0]
for item in newlist:
    if item > max:
        max=item

second_index=len(newlist)-3
second_largest=newlist[second_index]   
print(second_largest)   

    













