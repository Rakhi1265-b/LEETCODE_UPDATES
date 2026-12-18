class Solution:
    def isHappy(self, n: int) -> bool:
        while n!=1 and n!=4:
            total=0
            for i in str(n):
                total+= int(i)**2
            n=total
        return n==1