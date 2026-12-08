A = list(map(int, input("Enter an Array: ").split()))
n = len(A)
print("Before sorted: ",A)

for i in range(n):
    for j in range(0, n-i-1):
        if A[j] > A[j+1]:
            c = A[j]
            A[j] = A[j+1]
            A[j+1] = c

print("Sorted list:", A)