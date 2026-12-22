def merge_sort(arr):
    # If array has one or zero elements, it is already sorted
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    # Divide array into two parts and sort them
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    # Merge both sorted parts
    return merge(left, right)

def merge(left, right):

    # Take starting positions of both parts
    i = j = 0
    
    result = []
    # Compare elements from both lists
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    # Add remaining elements from left list
    while i < len(left):
        result.append(left[i])
        i += 1
        
    # Add remaining elements from right list
    while j < len(right):
        result.append(right[j])
        j += 1
    
    return result

arr = [28, 17, 44, 5, 10, 81, 11]

result = merge_sort(arr)

print("Original Array:", arr)
print("Sorted Array:", result)
