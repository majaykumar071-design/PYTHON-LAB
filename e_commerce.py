prices=[]
n=int(input("Enter number of products: "))
for i in range(n):
    p=int(input("Enter product price: "))
    prices.append(p)
target=int(input("Enter target price: "))
low=0
high=n-1
found=False
while low<=high:
    mid=(low+high)//2
    if prices[mid]==target:
        found=True
        break
    elif prices[mid]<target:
        low=mid+1
    else:
        high=mid-1
if found:
    print("price found")
    print("position: ",mid+1)
else:
    print("price is not foound")
    if high>=0:
        print("nearest low price: ",prices[high])
    elif low<n:
        print("nearest higher price: ",prices[low])