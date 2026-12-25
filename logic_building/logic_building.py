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

# check the largest number three numbers
a=int(input("enter first number: "))
b=int(input("enter second number: "))
c=int(input("enter third number: "))

if a>b and a>c:
    print("a is greater",a)
elif b>a and b>c:
    print("b is greater",b)
else:
    print("c is greater",c)    

# fibonacci series
a=0
b=1
for i in range(1,10):
 c=a+b
 print(a)
 a=b
 b=c


#  Print 1 to 100 Odd Numbers.
for i in range(1,101):
    if i%2==0:
        print(i)
    
# Check whether the given character is uppercase or lowercase.
char=input("enter a character: ")
code=ord(char)    # convert alphabet to numeric
if(code>=97 and code<=122):
    print("this is lowercase")
elif(code>=65 and code<=90):
    print("this is uppercase")
else:
    print("enter valid character")    

#  Check whether the given character is alphabet, digit or special symbol.
char=input("enter a character: ")
code=ord(char)    # convert alphabet to numeric
if(code>=97 and code<=122 or code>=65 and code<=90 ):
    print("this is alphabet")
elif(code>=48 and code<=57):
    print("this is number")
else:
    print("this is character")  



# Check Season Monsoon, Summer, Winter using switch Case 
value=int(input("enter 1, 2 or 3 : "))

match value:
    case 1:
        print("monsoon")
    case 2:
        print("summer")
    case 3:
        print("winter") 
    case _:
        print("invalid number")    


# To Print Solid Square Pattern 
for i in range(1,6):
    for j in range(1,6):
        print("*",end="")
    print()


# Problem Statement: To Print Solid Square Pattern
# 123 
# 123 
# 123 

for i in range(1,4):
    for j in range(1,4):
        print(j,end="")
    print()    

#Problem Statement: To Print Solid Square Pattern 
# 13579 
# 13579 
# 13579 
# 13579 

for i in range(1,5):
    for j in range(1,10):
        if j%2!=0:
            print(j,end="")
    print()        
            

# append() and extend()
s=[10,20,30,40]
s.append([50,60,70,80])
s.extend([90,100])

print(s)










