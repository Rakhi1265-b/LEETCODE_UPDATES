class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        ts=sum(nums)
        ls=0
        for i in range(0,len(nums)):
            rs=ts-ls-nums[i]
            if ls==rs:
                return i
            ls+=nums[i]
        return -1
        