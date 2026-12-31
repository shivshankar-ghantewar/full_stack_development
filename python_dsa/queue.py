# list implementation of queue 

class queue:
    def __init__(self):
        self.queue=[]

    def add(self,x):
        return self.queue.append(x)

    def remove(self):
        return self.queue.pop(0)

    def size(self):
        return len(self.queue)

    def front(self):
        return self.queue[0]

    def isempty(self):
        if len(self.queue)==0:
            return bool(-1)
        else:
            return bool(0)

    def printstack(self):
        return self.queue

queue1=queue()
queue1.add(20)         
queue1.add(30)         
queue1.add(40)         
queue1.add(50)


print(queue1.printstack())
print("front :-",queue1.front())
print("size :-",queue1.size())
queue1.remove()
print(queue1.printstack())
print("isempty:-",queue1.isempty())
queue1.remove()
print(queue1.printstack())
print("size :-",queue1.size())
print("front :-",queue1.front())



# # linkedlist implementation of queue

# class node:
#     def __init__(self,data):
#         self.data=data
#         self.next=None

# class queue:
#     def __init__(self):
#         self.front=None
#         self.rear=None
#         self.length=0

#     def push(self,x):
#         newnode=node(x)
#         self.length+=1
#         if self.front is None:
#             self.front=newnode
#             self.rear=newnode
#         else:
#             self.rear.next=newnode
#             self.rear=newnode

#     def pop(self):
#         if self.front is None:
#             return -1

#         x=self.front.data
#         self.front=self.front.next
#         self.length-=1
#         if self.rear==None:
#             self.rear=None
#         return x    

#     def getfront(self):
#          if self.front==None:
#              return -1
#          return self.front.data

#     def getsize(self):
#         return self.length

#     def printqueue(self):
#         temp=self.front
#         while temp!=None:
#             print(temp.data,end=" ")
#             temp=temp.next

# queue1=queue()
# queue1.push(10)    
# queue1.push(20)    
# queue1.push(30)    
# queue1.push(40)  

# queue1.printqueue()
# queue1.pop()
# print()
# queue1.printqueue()
# print()
# print(queue1.getsize())
# print(queue1.getfront())


