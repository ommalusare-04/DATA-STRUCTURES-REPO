nums=[9,65,4,58,23,77,7,4]
n=len(nums)
for i in range(1,n):
    key=nums[i]
    j=i-1
    while j >= 0 and nums[j]>key:
        nums[j+1]=nums[j]
        j=j-1
    nums[j+1]=key
print("sorted array is:",nums)