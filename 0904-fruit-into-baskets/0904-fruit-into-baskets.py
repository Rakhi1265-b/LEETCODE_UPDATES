class Solution:
    def totalFruit(self, fruits: list[int]) -> int:
        # max_len=0
        # for i in range(len(fruits)):
        #     mpp={}
        #     for j in range(i,len(fruits)):
        #         mpp[fruits[j]]=(mpp.get(fruits[j],0))+1
        #         if len(mpp)<=2:
        #             max_len=max(max_len,j-i+1)
        #         else:
        #             break
        # return max_len
        k=2
        l=0
        max_len=0
        mp={}
        for r in range(len(fruits)):
            mp[fruits[r]]=mp.get(fruits[r], 0) + 1
            while len(mp) > k:
                mp[fruits[l]]-= 1
                if mp[fruits[l]]==0:
                    del mp[fruits[l]]
                l+=1
            max_len=max(max_len,r-l+1)
        return max_len




        