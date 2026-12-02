class Solution:
    def reversePrefix(self, word: str, ch: str) -> str:
        if ch not in word:
            return word
        word=list(word)
        k=[]
        p=0
        for i in word:
            p+=1
            if i==ch:
               k.append(i)
               break
            k.append(i)
        k=k[::-1]
        # print(k)
        for j in range(p,len(word)):
            k.append(word[j])
        word="".join(k)
        return word