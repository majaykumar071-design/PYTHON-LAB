A=list(map(int,input("Enter array elements:").split()))
print("\nOriginal Array:",A)
value=int(input("Enter element to insert:"))
if len(A)>0:
    print("\nArray is not empty.")
    print("First element exists:",A[0])
    A.insert(0,value)
    print("Elements inserted successfully.")
else:
   print("\nArray exists but it is empty.")
   A.insert(0,value)
   print("Elements inserted successfully at index 0.")
   print("\nArray After Insertion:",A)
        
