class Solution:
    def isPalindrome(self, s: str) -> bool:
        a=[]
        for i in range(len(s)):
            if (s[i].isalpha()) or s[i].isdigit():
                a.append(s[i])
        a="".join(a)
        a=a.lower()
        # print(a)
        b=a[::-1]
        b=b.lower()
        # print(b)
        if a==b:
            return True
        else:
            return False

        