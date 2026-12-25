class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:
        n=len(nums)
        mp={}
        ans=[]
        for i in nums:
            mp[i]=mp.get(i,0)+1
        for i in mp:
            if mp[i]>(n/3):
                ans.append(i)
        return ans

        