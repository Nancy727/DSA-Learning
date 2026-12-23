class Solution:
    def maxArea(self, height: list[int]) -> int:
        maxi=float("-inf")
        n=len(height)
        left,right=0,n-1
        while left<right:
            newHeight=min(height[left],height[right])
            width=right-left
            area=newHeight*width
            maxi=max(maxi,area)
            if height[left]<height[right]:
                left+=1
            else:
                right-=1
        return maxi
        