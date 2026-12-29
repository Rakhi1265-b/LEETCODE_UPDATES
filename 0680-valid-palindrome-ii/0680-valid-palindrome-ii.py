class Solution:
    def validPalindrome(self, s: str) -> bool:
        st=0
        l=len(s)-1
        while(l>st):
            if s[st]!=s[l]:
                a = s[st+1:l+1]
                b = s[st:l]
                return a == a[::-1] or b == b[::-1]
            st+=1
            l-=1
        return True

        