class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        first=len(nums)
        last=len(nums)
        s=0
        l=len(nums)-1
        while(s<=l):
            mid=(s+l)//2
            if nums[mid]>=target:
                first=mid
                l=mid-1
            else:
                s=mid+1
        s=0
        l=len(nums)-1
        while(s<=l):
            mid=(s+l)//2
            if nums[mid]>target:
                last=mid
                l=mid-1
            else:
                s=mid+1 
        if first==last:
            return [-1,-1]
        return [first,last-1]    

        