class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l=0
        r=0
        m=0
        st=set()
        while(r<len(s)):
            if s[r] not in st:
                st.add(s[r])
                m=max(m,len(st))
                r+=1
            else:
                st.remove(s[l])
                l+=1
            # r+=1
        return m