# # list implementation of stack
# stack=[]

# stack.append(40)
# stack.append(50)
# stack.append(60)

# print(stack)

# stack.pop()

# print(stack)

# print(len(stack))

# # list implementation of stack using class

# class stack:
#     def __init__(self):
#         self.st=[]

#     def push(self,x):
#         self.st.append(x)

#     def pop(self) :
#         if len(self.st)==0:
#             return -1
#         else:
#             x=self.st[-1]
#             self.st.pop()
#             return x  

#     def top_item(self):
#         if len(self.st)==0:
#          return -1
#         else:
#             x=self.st[-1]
#             return x  
        
#     def length(self):
#      if len(self.st)==0:
#         return -1
#      else:
#         return len(self.st)

#     def printstack(self):
#        return self.st

# stack1=stack()
# stack1.push(7)
# stack1.push(8)
# stack1.push(3)
# stack1.push(2)
# print(stack1.printstack())
# stack1.pop()
# print(stack1.printstack())
# print(stack1.top_item())
# print(stack1.length())



# linkedlist implementation of stack 

class node:
    def __init__(self,data):
        self.data=data
        self.next=None

class stack:
    def __init__(self):
        self.top=None
        self.length=0

    def push(self,x):
        self.length+=1
        if self.top is None:
            self.top=node(x)
            return
        else:
            newnode=node(x)
            newnode.next=self.top
            self.top=newnode

    def pop(self):
        if self.top==None:
            return -1
        else:
            self.length-=1
            x=self.top.data
            self.top=self.top.next
            return x

        
    def gettop(self):
       if self.top==None:
           return -1
       else:
           return self.top.data   

    def get_length(self):
        return self.length

    def printstack(self):
        temp=self.top
        while temp!=None:
            print(temp.data, end=" ")
            temp=temp.next


stack2=stack()  
stack2.push(10)                           
stack2.push(20)
stack2.push(30)
stack2.push(40)
stack2.push(50)
stack2.push(60)
print(stack2.get_length())   
stack2.pop()
print(stack2.get_length())                        
stack2.printstack()
print()
print(stack2.gettop())




