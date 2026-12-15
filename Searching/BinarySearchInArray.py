
arr = [10, 20, 30, 40, 50, 60, 70, 80, 90]
key = int(input("Enter the number to search: "))
low = 0  # Starting index
high = len(arr) - 1  # Last index
while low <= high:
    mid = (low + high) // 2
    if arr[mid] == key:
        print("Element found at index:", mid)
        break
    elif arr[mid] < key:
        low = mid + 1  # Search right half
    else:
        high = mid - 1  # Search left half
else:
    print("Element not found")
