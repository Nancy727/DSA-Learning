class Solution:
    def sortColors(self, nums: list[int]) -> None:
        n=len(nums)
        left,right,mid=0,n-1,0
        while mid<=right:
            if nums[mid]==0:
                nums[mid],nums[left]=nums[left],nums[mid]
                left+=1
                mid+=1
            elif nums[mid]==1:
                mid+=1
            else:
                nums[mid],nums[right]=nums[right],nums[mid]
                right-=1
        