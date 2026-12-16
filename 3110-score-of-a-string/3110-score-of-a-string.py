class Solution:
    def scoreOfString(self, s: str) -> int:
        sum=0
        for i in range(len(s)-1):
            k=ord(s[i])-ord(s[i+1])
            k=abs(k)
            sum+=k
        return sum
        