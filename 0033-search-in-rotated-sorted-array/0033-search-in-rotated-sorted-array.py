class Solution:
    def search(self, nums: list[int], target: int) -> int:
        # for i in range(len(nums)):
        #     if target==nums[i]:
        #         return i
        #         break
        # else:
        #     return -1
        s=0
        e=len(nums)-1
        while(e>=s):
            mid=(e+s)//2
            if nums[mid]==target:
                return mid
            elif nums[s]<=nums[mid]:
                if nums[s]<=target<nums[mid]:
                    e=mid-1
                else:
                    s=mid+1
            else:
                if nums[mid]<target<=nums[e]:
                    s=mid+1
                else:
                    e=mid-1
        return -1



        