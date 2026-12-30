# 

### linkedlist

class node:
    def __init__(self,data):
        self.data=data
        self.next=None

       
a=node(10)    
b=node(20)    
c=node(30)    
d=node(40)

a.next=b
b.next=c
c.next=d  

head=a


# traversing
def printlinkedlist(head):
    curr=head
    while curr!=None:
        print(curr.data,end=" ")
        curr=curr.next

# e=node(50)
# # insertion at beginning 
# e.next=head
# head=e

# # insertion at end 
# f=node(60)
# if head == None:
#     head = f
# else:
#  curr=head
#  while curr.next!=None:
#     curr=curr.next
# curr.next=f


# # insert at kth position
# k=3
# curr=head
# newnode=node(80)
# for i in range(k-2):
#     curr=curr.next
# newnode.next=curr.next
# curr.next=newnode  


# # delete first element
# head=head.next

# # delete last node
# curr=head
# while curr.next.next!=None:
#     curr=curr.next
# curr.next=None    


# # delete kth position element 
# curr=head
# k=3
# for i in range(k-2):
#     curr=curr.next
# curr.next=curr.next.next

# printlinkedlist(head)



## find min and max

# curr=head
# min=head.data
# max=head.data

# while curr!=None:
#     if min>curr.data:
#         min=curr.data

#     if max<curr.data:
#         max=curr.data
    
#     curr=curr.next
# print(min)
# print(max)            




# reverse a linkedlist

def reverselinkedlist(head):

    prev = None
    curr = head

    while curr != None:

        nextnode = curr.next #10 ke next node ka reference save kar liya.

        curr.next = prev  # Ab 10 ka next None ho jayega.

        prev = curr  # Ab prev 10 ko point karega.

        curr = nextnode # Ab curr 20 par aa jayega.

    return prev


head = reverselinkedlist(head)  

printlinkedlist(head)