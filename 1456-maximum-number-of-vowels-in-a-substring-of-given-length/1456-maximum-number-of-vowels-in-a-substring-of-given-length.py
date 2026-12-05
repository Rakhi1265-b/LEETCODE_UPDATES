class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        # maxi=0
        # for i in range(len(s)-k+1):
        #     ss=s[i:i+k]
        #     t=0
        #     for j in range(len(ss)):
        #         if ss[j] in 'aeiou':
        #             t+=1
        #     maxi=max(maxi,t)
        # return maxi
        mvc=vc=0
        l=r=0
        while(r<len(s)):
            ch=s[r]
            if ch in 'aeiou':
                vc+=1
            if r-l+1==k:
                if vc>mvc:
                    mvc=vc
                chl=s[l]
                if chl in 'aeiou':
                    vc-=1
                l+=1
            r+=1
        return mvc