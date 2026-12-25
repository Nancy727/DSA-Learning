class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        n=len(nums)
        maxi=float('-inf')
        currSum=0
        for i in range (n):
            currSum+=nums[i]
            maxi=max(maxi,currSum)
            if currSum<0:
                currSum=0
        return maxi

        