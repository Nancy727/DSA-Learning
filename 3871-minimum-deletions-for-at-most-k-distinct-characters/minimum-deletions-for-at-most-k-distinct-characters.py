class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        mp={}
        count=0
        for i in s:
            mp[i]=mp.get(i,0)+1
        freq=sorted(mp.values())
        for i in range(len(mp)-k):
            count+=freq[i]
        return count

        