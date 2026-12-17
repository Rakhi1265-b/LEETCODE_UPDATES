class Solution:
    def reverseVowels(self, s: str) -> str:
        l=0
        r=len(s)-1
        k=list(s)
        while(r>l):
            if k[l] in 'aeiouAEIOU' and k[r] in 'aeiouAEIOU':
                k[l],k[r]=k[r],k[l]
                l+=1
                r-=1
            elif k[l] in 'aeiouAEIOU' and k[r] not in 'aeiouAEIOU':
                r-=1
            else:
                l+=1
        k="".join(k)
        return k
        # k=[]
        # for i in range(0,len(s)):
        #     if s[i] in 'aeiouAEIOU':
        #         k.append(s[i])
    
        # m=k[::-1]
        # c=0
        # t=[]
        # # print(m)
        # for i in range(0,len(s)):
        #     if s[i] in 'aeiouAEIOU':
        #         t.append(m[c])
        #         c+=1
        #     else:
        #         t.append(s[i])
        # # print(t)
        # t="".join(t)
        # # print(t)
        # return t
        

        