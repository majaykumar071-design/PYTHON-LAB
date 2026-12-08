A = list(map(int, input("Enter an Array: ").split()))
n = len(A)

for i in range(n):
    for j in range(0, n-i-1):
        if A[j] > A[j+1]:
            temp= A[j]
            A[j] = A[j+1]
            A[j+1] = temp
        print("After pass:",i+1,A)

print("Sorted list:", A)