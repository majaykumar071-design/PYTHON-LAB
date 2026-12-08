n=int(input("Enter the number of elements:"))
numbers=[]
for i in range(n):
    element=int(input(f"enter element{i+1}:"))
    numbers.append(element)
    print("\n created list:",numbers)
if len(numbers)>0:       
    print("\n---indexing---")
    print("fast element(index0):",numbers[0])
    print("last element(index-1):",numbers[-1])
    index=int(input("enter an index to access:"))
    if-len(numbers)<=index<len(numbers):
        print("element at index",index,":",numbers[index])
    else:
        print("Invalid index!")
        print("\n---slicing---")
        start=int(input("Enter starting index:"))
        end=int(input("Enter ending index:"))
        print("sliced list:",numbers[start:end])
else:   
   print("The list is empty.Indexing and slicing are skipped.")

