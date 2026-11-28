class Solution:
    def maxArea(self, height: list[int]) -> int:
        l=0
        r=len(height)-1
        maxi=0
        while(l<r):
            if height[l]<height[r]:
                m=height[l]*(r-l)
                # print(m)
                maxi=max(maxi,m)
                l+=1
            else:
                m=height[r]*(r-l)
                # print(m)
                maxi=max(maxi,m)
                r-=1   
        return maxi    

        