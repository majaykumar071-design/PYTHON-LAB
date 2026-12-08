n= int(input("Enter the number of elements in List A: "))
A = []
for i in range(n):
    value = int(input(f"Enter element {i + 1}: "))
    A.append(value)
print("\nList A:", A)

# Step 2: Create the second list
m = int(input("\nEnter the number of elements in List B: "))
B = []
for i in range(m):
    value = int(input(f"Enter element {i + 1}: "))
    B.append(value)
print("List B:", B)

# Step 3: List operations
print("\n--- LIST OPERATIONS ---")
print("Concatenation (A + B):", A + B)
print("Repetition (A * 2):", A * 2)
search_value = int(input("Enter a value to search in List A: "))
print("Is", search_value, "present in A?", search_value in A)
print("Is", search_value, "absent from A?", search_value not in A)
if len(A) > 0:
    index = int(input("Enter index to update in List A: "))
    if -len(A) <= index < len(A):
        new_value = int(input("Enter the new value: "))
        A[index] = new_value
        print("List A after updating:", A)
    else:
        print("Invalid index. List A is unchanged.")
    delete_index = int(input("Enter index to delete from List A: "))
    if -len(A) <= delete_index < len(A):
        del A[delete_index]
        print("List A after deletion:", A)
    else:
        print("Invalid index. List A is unchanged.")
else:
    print("List A is empty; update and deletion are skipped.")

# Step 4: Built-in functions
print("\n--- BUILT-IN FUNCTIONS ---")
if len(A) > 0:
    print("Length:", len(A))
    print("Minimum:", min(A))
    print("Maximum:", max(A))
    print("Sum:", sum(A))
    print("Sorted list:", sorted(A))
else:
    print("List A is empty; numeric functions are skipped.")

# Step 5: List methods
print("\n--- LIST METHODS ---")

value = int(input("Enter a value to append: "))
A.append(value)
print("After append():", A)

extra = input(
    "Enter additional integers separated by spaces (or press Enter): "
).strip()
if extra:
    extra_values = list(map(int, extra.split()))
    A.extend(extra_values)
print("After extend():", A)
insert_index = int(input("Enter index for insertion: "))
insert_value = int(input("Enter value to insert: "))
if -len(A) <= insert_index <= len(A):
    A.insert(insert_index, insert_value)
    print("After insert():", A)
else:
    print("Invalid insertion index. List A is unchanged.")
remove_value = int(input("Enter a value to remove: "))
if remove_value in A:
    A.remove(remove_value)
    print("After remove():", A)
else:
    print("Value not found. List A is unchanged.")
if len(A) > 0:
    removed = A.pop()
    print("Element removed by pop():", removed)
    print("After pop():", A)
else:
    print("List is empty; pop() is skipped.")


A.sort()
print("After sort():", A)
A.reverse()
print("After reverse():", A)
count_value = int(input("Enter a value to count: "))
print("Occurrences of", count_value, ":", A.count(count_value))
print("\nFinal List A:", A)
print("Program completed successfully.")