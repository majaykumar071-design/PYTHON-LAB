n=int(input("Enter the number of elements in set A: "))
A=set()
for i in range(n):
    value=int(input(f"Enter elements{i+1} for set A: "))
    A.add(value)

m=int(input("Enter the number of elements in set B: "))
B=set()
for i in range(m):
    value=int(input(f"Enter elements{i+1} for set B: "))
    B.add(value)    

print("\n---SET CREATION---")
print("Set A: ",sorted(A))
print("Set B: ",sorted(B))

print("\n---SET OPERATIONS---")
print("union(A|B): ",sorted(A|B))
print("Intersection(A&B): ",sorted(A&B))
print("Difference(A-B): ",sorted(A-B))
print("Difference(B-A): ",sorted(B-A))
print("SymmetricDifference(A^B): ",sorted(A^B))


search_value=int(input("\nEnter a value to search in set A:  "))
print("Is",search_value,"present in set A?",search_value in A)


new_value=int(input("Enter a value to add in set A:  "))
A.add(new_value)
print("After add(): ",sorted(A))

extra=input("Enter additional integers separeted  by spaces: ").strip()
if extra:
    extra_values=set(map(int,extra.split()))
    A.update(extra_values)
print("After updated: ",sorted(A))


Remove_value=int(input("Enter a value to discard from  set A:  "))
A.discard(Remove_value)
print("After discard: ",sorted(A))

print("is A a subset of B?",A.issubset(B))
print("is A a superset of B?",sorted(B))

print("\nFinal set A: ",sorted(A))
print("\nFinal set B: ",sorted(B))

print("Program completed succesfully.")