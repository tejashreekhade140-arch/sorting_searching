
def bubble_sort(arr):
    n = len(arr)
    # Repeat the sorting process
    for i in range(n):
        
        # Compare adjacent elements
        for j in range(0, n - i - 1):

            # If first element is greater, swap them
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    
    return arr

arr = input("Enter array elements: ").split()

for i in range(len(arr)):
    arr[i] = int(arr[i])

result = bubble_sort(arr)

print("Sorted Array:", result)