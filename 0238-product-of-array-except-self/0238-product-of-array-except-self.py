class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        # # for i in range(len(nums)):
        # #     if nums[i]!=0:
        # #         tp*=nums[i]
        # fl=[]

        # for i in range(len(nums)-1):
        #     k=nums[i+1]
        #     for j in range(len(nums)):
        #         if i!=j and i+1!=j:
        #             k*=nums[j]
        #     fl.append(k)
        # # print(fl)
        # m=nums[0]
        # for i in range(1,len(nums)-1):
        #     m=m*nums[i]
        # fl.append(m)
        # return fl
        fl=[-1]*len(nums)
        fb=[-1]*len(nums)
        fl[0]=1
        for i in range(1,len(nums)):
            fl[i]=fl[i-1]*nums[i-1]
        # print(fl)
        fb[-1]=1
        for i in range(len(nums)-2,-1,-1):
            fb[i]=fb[i+1]*nums[i+1]
        # print(fb)
        k=[]
        for i in range(len(nums)):
            k.append(fb[i]*fl[i])
        return k





        