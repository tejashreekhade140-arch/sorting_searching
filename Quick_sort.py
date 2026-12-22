
def partition(arr, low, high):

    pivot = arr[low]
    i = low + 1
    j = high
    # Find elements and swap them
    while i <= j:
        while i <= high and arr[i] <= pivot:
            i += 1
        while arr[j] > pivot:
            j -= 1
        if i <= j:
            arr[i], arr[j] = arr[j], arr[i]

    # Place pivot in correct position
    arr[low], arr[j] = arr[j], arr[low]
    return j

def quick_sort(arr, low, high):

    if low < high:

        # Find pivot position
        p = partition(arr, low, high)

        quick_sort(arr, low, p - 1)
        quick_sort(arr, p + 1, high)

    return arr

arr = input("Enter array elements: ").split()

for i in range(len(arr)):
    arr[i] = int(arr[i])
    
# Call quick sort
result = quick_sort(arr, 0, len(arr) - 1)
print("Sorted Array:", result)
