#  Swap two numbers without using third variables. 
a=int(input("enter a"))
b=int(input("enter b"))
a=a+b
b=a-b
a=a-b

print("swapped a=",a)
print("swapped b=",b)