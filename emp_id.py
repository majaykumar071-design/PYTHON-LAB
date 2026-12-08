emp_ids=[10,20,30,40,50]
key=int(input("Enter emp_id: "))
low=0

high=len(emp_ids)-1
Found=False
while low<=high:
    mid=(low+high)//2
    if emp_ids[mid]==key:
        Found=True
        break
    elif emp_ids[mid]==key:
        low=mid+1
    else:
        high=mid-1
if Found:
    print("Employee ID found")
    print("Employee Position: ",mid+1)
else:
    print("Employee ID not found")