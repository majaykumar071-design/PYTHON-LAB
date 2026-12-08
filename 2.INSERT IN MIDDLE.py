A=list(map(int,input("Enter Array Elements: ").split()))
print("\nArray Before Insertion: ",A)
n=len(A)
print("Length Of Array:",n)

if n%2==0:
    print("Array Length is EVEN.")
else:
    print("Array Length is ODD.")

pos=(n//2)+1
print("Element will inserted at position: ",pos)
value=int(input("Enter Element to insert: "))
A.insert(pos-1,value)

print("\nArray After insertion: ",A)
