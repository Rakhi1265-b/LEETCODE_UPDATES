class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        nzi=0
        for zi in range(len(nums)):
            if nums[zi]!=0:
                nums[nzi],nums[zi]=nums[zi],nums[nzi]
                nzi+=1
        return nums
            

        # b=[]
        # c=0
        # for i in range(len(nums)-1,-1,-1):
        #     if nums[i]==0:
        #         nums.pop(i)
        #         c+=1
        # for j in range(c):
        #     nums.append(0)
        # print(nums)
        nzi=0
        for i in range(0,len(nums)):
            if nums[i]!=0:
                nums[nzi],nums[i]=nums[i],nums[nzi]
                nzi+=1
                # print(nums)
        
       