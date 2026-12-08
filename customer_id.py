id=[]
n=int(input("Enter no of customer ids: "))
for i in range (n):
    x=int(input("Enter customer id: "))
    id.append(x)
target=int(input("Enter customer ID to search:"))
low=0
high=n-1
result=-1
while low<=high:
    mid=(low+high)//2
    if id[mid]==target:
        result=mid
        high=mid-1
    elif id[mid]<target:
            low=mid+1
    else:
            high=mid-1
if result!=-1:
        print("Customer id found")
        print("first index position:",result)
else:
        print("Customer Id not found")