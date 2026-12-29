class node:
    def __init__(self,data):
        self.data=data
        self.next=None

a=node(3)
b=node(4)
c=node(5)

a.next=b
b.next=c

head=a


# traversing 
def printlinkedlist(head):
 curr=head
 while curr!=None:
    print(curr.data,end="  ")
    curr=curr.next
    
# printlinkedlist(head)

# insertion at beggining
newnode=node(6)
newnode.next=head
head=newnode

# printlinkedlist(head)

# insertion at end

newnode=node(7)
curr=head
while curr.next!=None:
   curr=curr.next

curr.next=newnode
printlinkedlist(head)   
        