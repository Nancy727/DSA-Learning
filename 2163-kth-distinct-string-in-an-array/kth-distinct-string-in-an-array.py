class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        mp={}
        count=0
        for i in arr:
            mp[i]=mp.get(i,0)+1
        for i in mp:
            if mp[i]==1:
                count+=1
                if count==k:
                    return i
        return ""
        