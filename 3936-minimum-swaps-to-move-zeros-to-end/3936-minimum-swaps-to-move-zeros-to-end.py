class Solution:
    def minimumSwaps(self, nums: list[int]) -> int:
        # nzi=0
        # c=0
        # for i in range(len(nums)):
        #     if nums[i]!=0:
        #         nums[i],nums[nzi]=nums[nzi],nums[i]
        #         c+=1
        #         nzi+=1
        # return c
        l=0
        r=len(nums)-1
        c=0
        while(r>l):
            if nums[l]==0 and nums[r]!=0:
                c+=1
                nums[r]=nums[l]
                nums[l]=nums[r]
                l+=1
                r-=1
            elif nums[l]!=0:
                l+=1
            else:
                r-=1
        return c
            


        