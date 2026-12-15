class Solution:
    def minimumTotal(self, triangle: list[list[int]]) -> int:
        k=[]
        for i in range(len(triangle)-2,-1,-1):
            m=10**6
            for j in range(len(triangle[i])):
                triangle[i][j] += min( triangle[i + 1][j],triangle[i + 1][j + 1])
        return triangle[0][0]
        #input:[[-1],[2,3],[1,-1,-3]]
        #the min value from each nested array:[-1, 2, -3]
        #my output:-2
        #expected:-1
        
