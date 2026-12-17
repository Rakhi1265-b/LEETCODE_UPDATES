class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        m=min(len(word1),len(word2))
        word1=list(word1)
        word2=list(word2)
        k=[]
        for i in range(m):
            k.append(word1[i])
            k.append(word2[i])
        # print(k)
        if m<len(word1):
            k.extend(word1[m:])
        if m<len(word2):
            k.extend(word2[m:])
        k="".join(k)
        return k
        
