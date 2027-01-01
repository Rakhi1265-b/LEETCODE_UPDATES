class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:
        if len(nums)==1:
            return nums
        s={}
        for i in nums:
            if i in s:
                s[i]+=1
            else:
                s[i]=1
        n=[]
        for key,values in s.items():
            if values>len(nums)//3:
                n.append(key)
        return n
        