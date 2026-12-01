class Solution:
    def findMissingElements(self, nums: List[int]) -> List[int]:
        array=[]
        nums=sorted(nums)
        m=min(nums)
        while(max(nums)!=m):
            m+=1
            if m not in nums:
                array.append(m)
        return array
        