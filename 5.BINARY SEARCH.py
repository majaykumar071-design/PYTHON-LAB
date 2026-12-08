A=list(map(int,input("Enter Array Elements: ").split()))
if A!=sorted(A):
    print("Please enter elements in ascending order.")
else:
    key=int(input("Enter Element to Search: "))
    low=0
    high=len(A)-1
    found=False
    iteration=1

    while low<=high:
        mid=(low+high)//2
        print("\niteration: ",iteration)
        print("Low= ",low)
        print("HIGH= ",high)
        print("MID= ",mid)
        print("A[MID]= ",A[mid])

        if A[mid]==key:
            print("Element Found")
            print("Array Index:",mid)
            print("Element Postion: ",mid+1)
            found=True

            break
        elif key<A[mid]:
            print("Search in left half")
            high=mid-1
        else:
            print("Search in right half")
            low=mid+1
            iteration+=1
if not found:
        print("\nElement Not Found.")
