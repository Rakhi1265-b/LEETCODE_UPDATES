class Solution:
    def validPalindrome(self, s: str) -> bool:

        def palin(st):
            s=0
            l=len(st)-1
            while(l>s):
                if st[l]!=st[s]:
                    return False
                l-=1
                s+=1
            return True
        # m=set(s)
        if palin(s):
            return True
        else:
            start=0
            end=len(s)-1
            while(end>start):
                if s[start]==s[end]:
                    start+=1
                    end-=1
                else:
                    r=s[start:end]
                    l=s[start+1:end+1]
                    if palin(r) or palin(l):

                        return True
                
                    return False
            return True
            

        














        # st=0
        # l=len(s)-1
        # while(l>st):
        #     if s[st]!=s[l]:
        #         a = s[st+1:l+1]
        #         b = s[st:l]
        #         return a == a[::-1] or b == b[::-1]
        #     st+=1
        #     l-=1
        # return True

        