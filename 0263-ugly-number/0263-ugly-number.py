class Solution:
    def isUgly(self, n: int) -> bool:
        if n<=0:
            return False
        else:
            for i in [2,3,5]:
                while n%i==0:
                    n=n//i
        return n==1

        # n=abs(n)
        # m=[]
        # for i in range(2,n):
        #     if n%i==0:
        #         m.append(i)
        # count=0
        # print(m)
        # for i in range(len(m)):
        #     fc=0
        #     for j in range(1,m[i]+1):
        #         if m[i]%j==0:
        #             fc+=1
        #     if fc==2:
        #         if m[i] not in [2,3,5]:
        #             return False
        # #  else:
        # #     return True

        # else:
        #     return True
        
                
        

        