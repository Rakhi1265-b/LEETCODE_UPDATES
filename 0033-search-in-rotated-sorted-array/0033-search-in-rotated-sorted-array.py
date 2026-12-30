class Solution:
    def search(self, nums: list[int], target: int) -> int:
        for i in range(len(nums)):
            if target==nums[i]:
                return i
                break
        else:
            return -1
        # k=nums
        # nums.sort()
        # s=0
        # l=len(nums)-1
        # while(s<=l):
        #     mid=(s+l)//2
        #     if nums[mid]==target:
        #         return mid
        #     elif nums[mid]>target:
        #         l=mid-1

        #     else:
        #         s=mid+1
        # else:
        #     return -1
        