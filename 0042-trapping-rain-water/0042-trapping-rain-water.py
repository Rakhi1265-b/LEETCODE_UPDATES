class Solution:
    def trap(self, height: list[int]) -> int:
        # tw=0
        # # for i in range(len(height)):
        # #     m1=m2=height[i]
        # #     for l in range(i+1,len(height)):
        # #         if height[l]>m2:
        # #             m2=height[l]
        # #     for k in range(0,i):
        # #         if height[k]>m1:
        # #             m1=height[k]
        # #     mini=min(m1,m2)
        # #     tw+=(mini-height[i])
        # # return tw
        # lm=[height[0]]*len(height)
        # lr=[height[-1]]*len(height)
        # m=height[0]
        # for i in range(0,len(height)):
        #     if height[i]>m:
        #         m=height[i]
        #     lm[i]=m
        # m=height[-1]
        # for i in range(len(height)-1,-1,-1):
        #     if height[i]>m:
        #         m=height[i]
        #     lr[i]=m
        # for k in range(len(height)):
        #     m1=lm[k]
        #     m2=lr[k]
        #     mini=min(m1,m2)
        #     tw+=(mini-height[k])
        # return tw













        tw=0
        lm=[height[0]]*len(height)
        lr=[height[-1]]*len(height)
        m=lm[0]
        for i in range(len(lm)):
            if height[i]>m:
                m=height[i]
            lm[i]=m
        n=lr[-1]
        for i in range(len(lr)-1,-1,-1):
            if height[i]>n:
                n=height[i]
            lr[i]=n
        for i in range(len(height)):
            n1=lm[i]
            n2=lr[i]
            mini=min(n1,n2)
            tw+=(mini-height[i])
        return tw
        
