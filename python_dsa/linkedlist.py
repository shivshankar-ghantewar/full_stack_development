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



# insertion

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
# printlinkedlist(head)   


# insertion at kth position

k=3
newnode=node(8)

curr=head

for i in range(k-1):
   curr=curr.next

newnode.next=curr.next
curr.next=newnode

# printlinkedlist(head)

# deletion

# delete first  node
head=head.next
# printlinkedlist(head)

# delete last node

curr=head
while curr.next.next!=None:
   curr=curr.next
curr.next=None   
# printlinkedlist(head)   


# delete kth element 

k=2
curr=head

for i in range(k-1):
   curr=curr.next

curr.next=curr.next.next 

printlinkedlist(head)
