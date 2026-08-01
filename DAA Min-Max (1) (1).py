def max_min(arr, low, high):
    if low == high:
        return arr[low], arr[low]

    if high == low + 1:
        if arr[low] > arr[high]:
            return arr[low], arr[high]
        else:
            return arr[high], arr[low]

    mid = (low + high) // 2

    max1, min1 = max_min(arr, low, mid)
    max2, min2 = max_min(arr, mid + 1, high)

    maximum = max(max1, max2)
    minimum = min(min1, min2)

    return maximum, minimum


arr = [12, 45, 7, 89, 23, 6, 34]

maximum, minimum = max_min(arr, 0, len(arr) - 1)

print("Array:", arr)
print("Maximum:", maximum)
print("Minimum:", minimum)
