class Solution:
    def reverseStr(self, s: str, k: int) -> str:
        l=0
        r=k
        # s=list(s)
        m=[]
        c=1
        while(len(s)>l):
            ss=s[l:r]
            l+=k
            r+=k
            if c%2!=0:
                # ss=s[l:r]
                ss=ss[::-1]
                m.append(ss)
                c+=1
            else:
                m.append(ss)
                c+=1
        print(m)
        m="".join(m)
        return m
        
        