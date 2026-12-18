class Solution:
    def reverseByType(self, s: str) -> str:
        # l=0
        # r=len(s)-1
        # a=list(s)
        # while(r>l):
        #     if a[i].isalpha() and 
        k=[]
        l=[]
        for i in s:
            if i.isalpha():
                k.append(i)
            elif not(i.isalnum()):
                l.append(i)
        # print(k)
        # print(l)
        k=k[::-1]
        l=l[::-1]
        ans=[]
        c1=0
        c2=0
        for i in range(len(s)):
            if s[i].isalpha():
                ans.append(k[c1])
                c1+=1
            elif not(s[i].isalnum()):
                ans.append(l[c2])
                c2+=1
        # print(ans)
        ans="".join(ans)
        return ans
        

