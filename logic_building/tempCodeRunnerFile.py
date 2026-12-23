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