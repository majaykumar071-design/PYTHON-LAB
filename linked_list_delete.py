class node:
    def __init__(self,value):
        self.Data=value
        self.Link=None
front=None
rear=None

n=int(input("Enter the number of Nodes: "))
for i in range(n):
    value=int(input("Enter node values: "))
    temp=node(value)
    if front is None:
        front=temp
        rear=temp
    else:
        rear.Link=temp
        rear=temp

position=int(input("Enter position to delete: "))
if position<1:
    print("Invalid position")
elif front is None:
    print("List is empty")

elif position==1:
    if front==rear:
        front=None
        rear=None
    else: front=front.Link
else:
    temp=front
    for i in range(position-2):
        if temp is not None:
            temp=temp.Link
if temp is None or temp.Link is None:
    print("Invalid position")
    
else:
    temp.Link=temp.Link.Link
    if temp.Link is None:
        rear=temp
temp=front
print("Linked list: ")
while temp is not None:
    print(temp.Data,end="->")
    temp=temp.Link
print("None")
        