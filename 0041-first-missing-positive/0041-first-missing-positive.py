class Solution:
    def firstMissingPositive(self, nums: list[int]) -> int:
        # if len(nums)<2:
        #     if nums[0]<0:
        #         return 1
        #     else:
        #         m=min(nums)
        #         if m>1 :
        #             return 1
        #         else:
        #             while(True):
        #                 m+=1
        #                 if m not in nums:
        #                     return m


        # else:
        #     for i in range(len(nums)-1):
        #         if nums[i]<0:
        #             nums.remove(nums[i])
        #     print(nums)
        #     m=min(nums)
        #     if m <0:
        #         return 1
        #     elif m>1 :
        #         return 1
        #     else:
        #         while(True):
        #             m+=1
        #             if m not in nums:
        #                 return m
        # s=[]
        # for i in nums:
        #     if i>=0:
        #         s.append(i)
        # if len(s)==0:
        #     return 1
        # m=0
        # maxi=max(s)
        # # print(s)
        # while(m<maxi):
        #     m+=1
        #     if m not in s:
        #         return m
        # else:
        #     return maxi+1
        s = set(nums)
        m = 1
        while m in s:
            m += 1

        return m