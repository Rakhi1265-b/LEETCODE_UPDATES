class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        n=len(s1)
        for i in range(len(s2)-n+1):
            ss=s2[i:i+n]
            ss=sorted(ss)
            s1=sorted(s1)
            # print(ss)
            if ss==s1:
                return True
        else:
            return False
        