class Solution:
    def reverseWords(self, s: str) -> str:
        a=s.split()
        b=[]
        for i in range(len(a)-1,-1,-1):
            b.append(a[i])
        print(b)
        b=" ".join(b)
        return b
