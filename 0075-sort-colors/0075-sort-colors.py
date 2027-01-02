class Solution:
    def sortColors(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        # for i in range(len(nums)-1):
        #     for j in range(len(nums)-i-1):
        #         if nums[j]>nums[j+1]:
        #             nums[j],nums[j+1]=nums[j+1],nums[j]
        # return nums
        # l=0
        # r=len(nums)-1
        # while(r>l):
        #     if nums[r]==0:
        #         nums[r],nums[l]=nums[l],nums[r]
        #         r-=1
        #         l+=1
        
        #     elif nums[r]==1 and nums[r]!=0:
        #         nums[r],nums[l]=nums[l],nums[r]
        #         r-=1
        #         l+=1
        #     else:
        #         r-=1
        #         l+=1
        # return nums
        cnt0=0
        cnt1=0
        cnt2=0
        for i in range(len(nums)):
            if nums[i]==0:
                cnt0+=1
            elif nums[i]==1:
                cnt1+=1
            else:
                cnt2+=1
        for i in range(len(nums)):
            if cnt0!=0:
                cnt0-=1
                nums[i]=0
            elif cnt1!=0:
                cnt1-=1
                nums[i]=1
            else:
                nums[i]=2
        return nums
