class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n=len(nums)
        minAvg=float('inf')
        left=0
        ans=0
        total=sum(nums)
        for i in range (n):
            left+=nums[i]
            right=total-left
            leftavg=left//(i+1)
            if i==n-1:
                rightavg= 0
            else:
                rightavg=right//(n-i-1)
            diff=abs(leftavg-rightavg)
            if diff<minAvg:
                minAvg=diff
                ans=i

            
            
        return ans
        