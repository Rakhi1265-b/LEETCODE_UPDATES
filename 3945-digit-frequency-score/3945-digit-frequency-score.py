class Solution:
    def digitFrequencyScore(self, n: int) -> int:
        k=str(n)
        s=set(k)
        # print(s)
        ans=0
        for i in s:
            m=k.count(i)
            ans=ans+(m*int(i))
        return ans

        