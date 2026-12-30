class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        nums=list(nums)
        if target in nums:
            for i in range(len(nums)):
                if nums[i]==target:
                    return i
        else:
            m=min(nums)
            j=1
            while(True):
                m+=1
                if m>target:
                    return 0
                elif m == target:
                    return j
                if m in nums:
                    j+=1

    

