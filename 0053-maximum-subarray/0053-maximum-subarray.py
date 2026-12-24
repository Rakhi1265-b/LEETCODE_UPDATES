class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        maxi=-10**6
        sum=0

        for i in range(len(nums)):
            sum+=nums[i]
            if sum>maxi:
                maxi=sum
            if sum<0:
                sum=0
        return maxi
            # for j in range(i,len(nums)):
            #     if nums[j]>0:
            #         sum+=nums[j]
            #         maxi=max(maxi,sum)
        # return maxi

