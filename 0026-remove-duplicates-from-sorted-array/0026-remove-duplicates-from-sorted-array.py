class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        n=0
        for i in range(1,len(nums)):
            if nums[i]!=nums[n]:
                n+=1
                nums[n],nums[i]=nums[i],nums[n]
        return n+1
        













        # nzi=0
        # for zi in range(1,len(nums)):
        #     if nums[zi]!=nums[nzi]:
        #         nzi+=1
        #         nums[nzi]=nums[zi]
                
        # return nzi+1
                
        # if not nums:
        #     return 0
        # n = sorted(set(nums))
        # b = []
        # b.append(n[0])
        # for i in range(len(n) - 1):
        #     if n[i + 1] != n[i]:
        #         b.append(n[i + 1])
        # for i in range(len(b)):
        #     nums[i] = b[i]
        # return len(b)