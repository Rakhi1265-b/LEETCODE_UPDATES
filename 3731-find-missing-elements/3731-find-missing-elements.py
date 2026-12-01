class Solution:
    def findMissingElements(self, nums: List[int]) -> List[int]:
        array=[]
        m=min(nums)
        nums.sort()
        # print(nums)
        # print(m)
        while(max(nums)!=m):
            m+=1
            if m not in nums:
                array.append(m)
        return array
        