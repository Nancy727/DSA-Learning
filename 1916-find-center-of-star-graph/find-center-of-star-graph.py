class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        # arr_1d=[j for i in edges for j in i]
        # mp={}
        # for i in arr_1d:
        #     mp[i]=mp.get(i,0)+1
        # return max(mp,key=mp.get)

        if edges[0][0] in edges[1]:
            return edges[0][0]
        return edges[0][1]

        