class Solution:
    def reverseOnlyLetters(self, s: str) -> str:
        l=0
        r=len(s)-1
        s=list(s)
        while(r>l):
            if s[l].isalpha() and s[r].isalpha():
                s[l],s[r]=s[r],s[l]
                l+=1
                r-=1
            elif s[l].isalpha() and not(s[r].isalpha()):
                r-=1
            else:
                l+=1
        s="".join(s)
        return s
                
        