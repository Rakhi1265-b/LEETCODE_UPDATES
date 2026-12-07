class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        mini=float('inf')
        l=0
        r=0
        sum=0
        while(r<len(nums)):
            sum+=nums[r]
            while target <= sum:
                mini=min(mini,r-l+1)
                sum-=nums[l]
                l+=1
            
            r+=1
        return mini if mini!=float('inf') else 0
        