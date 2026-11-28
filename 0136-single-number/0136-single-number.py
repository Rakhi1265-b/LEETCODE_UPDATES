class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        b={}
        for i in range(len(nums)):
            if nums[i] in b:
                b[nums[i]]+=1
            else:
                b[nums[i]]=1
        for i in range(len(nums)):
            if b[nums[i]] == 1:
                return nums[i]
            # f=0
            # for j in range(len(nums)):
            #     if nums[i]==nums[j]:
            #         f+=1
            # if f==1:
            #     return(nums[i])
        