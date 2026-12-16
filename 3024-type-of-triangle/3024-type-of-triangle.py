class Solution:
    def triangleType(self, nums: List[int]) -> str:
        # su=sum(nums[:2])
        # # print(su)
        # c=0
        # if nums[0]+nums[-1]==su and nums[0]+nums[-1]> nums[1] :
        #         c=c+1
        # if nums[0]+nums[1]==su and nums[0]+nums[1]> nums[2] :
        #     c+=1
        # if nums[1]+nums[2]==su and nums[1]+nums[2]> nums[0] :
        #     c+=1
        # if c==3:
        #     return "equilateral"
        # elif c==2:
        #     return "isosceles"
        # elif c==1:
        #     return "scalene"
        # else:
        #     return "none"
        a,b,c =sorted(nums)
        if a+b<= c:
            return "none"
        n=len(set(nums))
        if n == 1:
            return "equilateral"
        elif n == 2:
            return "isosceles"
        else:
            return "scalene"