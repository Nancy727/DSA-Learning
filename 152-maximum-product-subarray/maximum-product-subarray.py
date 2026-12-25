class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        maxi=nums[0]
        currMax=nums[0]
        currMin=nums[0]
        n=len(nums)
        for i in range (1,n):
            if nums[i]<0:
                currMax,currMin=currMin,currMax
            currMax=max(nums[i],currMax*nums[i])
            currMin=min(nums[i],currMin*nums[i])
            maxi=max(currMax,maxi)
        return maxi