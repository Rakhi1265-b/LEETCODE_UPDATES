class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:

        ans=[]
        n=len(nums)
        nums.sort()
        if n<3:
            return ans
        else:
            # nums.sort()
            for i in range(n-2):
                l=i+1
                r=n-1
                if i>0 and nums[i]==nums[i-1]:
                    continue
                while(r>l):
                    c=nums[i]+nums[r]+nums[l]
                    if c>0:
                        r-=1
                    elif c<0:
                        l+=1
                    else:
                        ans.append([nums[i],nums[r],nums[l]])
                        r-=1
                        l+=1
                        while(r>l and nums[l]==nums[l-1]):
                            l+=1
                        while(r>l and nums[r]==nums[r+1]):
                            r-=1
            return ans
                        
                        

        # r=[]
        # m=set()
        # for i in range(len(nums)):
        #     s=set()
        #     for j in range(i+1,len(nums)):
        #         t=-(nums[i]+nums[j])
        #         if t in s:
        #             tl=tuple(sorted([nums[i],nums[j],t]))
        #             m.add(tl)
        #         s.add(nums[j])
        # return [list(i) for i in m]
                











                # s=set()
                # for k in range(j+1,len(nums)):
                #     f=[nums[i],nums[j],nums[k]]
                    # print(f)
                    # f=tuple(sorted(f))
                    # if sum(f)==0:
                        # s.add(f)
        # return [list(i) for i in s]

                        
        # l=0
        # r=len(a)-1
        # while(r>l):
        #     if 
        # l1=0
        # l2=1
        # b=[]
        # for i in range(len(nums)):
        #     if nums[i]==-(l1+l2):
        #         k=[nums[i],nums[l1],nums[l2]]
        #         b.append(k)
        #         l1+=1
        #         l2+=1
        # return b
