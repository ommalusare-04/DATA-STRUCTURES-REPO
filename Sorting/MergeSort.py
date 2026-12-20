def merge_array(left,right):
    result=[]
    i,j=0,0
    n,m=len(left),len(right)
    while i < n and j < m:
        if left[i]<=right[j]:
            result.append(left[i])
            i+=1
        else:
            result.append(right[j])
            j+=1
    if i<n:
        while i < n:
            result.append(left[i])
            i+=1
    if j < m:
        while j < m:
            result.append(right[j])
            j+=1

    return result

def merge_sort(nums):
    if len(nums)<=1:
        return nums
    mid=len(nums)//2
    left=nums[:mid]
    right=nums[mid:]

    left=merge_sort(left)
    right=merge_sort(right)

    return merge_array(left,right)

nums=[9,65,4,58,23,77,7,4]
print(merge_sort(nums))
