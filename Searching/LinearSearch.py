arr = [10, 20, 30, 40, 50]
key = int(input("Enter element to search: "))

# linear search
for i in range(len(arr)):
    if arr[i]==key:
        print(f"Found at position {arr[i]} at index {i}")
        break
else:
    print("not found")


