nums=[9,65,4,58,23,77,7,4]
n=len(nums)
for i in range(n-1,0,-1):
    for j in range(0,i):
        if nums[j]>nums[j+1]:
            nums[j],nums[j+1]=nums[j+1],nums[j]

print("sorted array is:",nums)