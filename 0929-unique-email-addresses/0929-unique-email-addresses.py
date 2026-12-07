class Solution:
    def numUniqueEmails(self, emails: list[str]) -> int:
        l=set()
        for i in emails:
            a=i.split('@')
            k=a[0]
            # print(k)
            # print("------------------------------")
            k=k.replace(".","")
            if '+' in k:
                t=k.find('+')
                k=k[:t]

            # print(k)
            # print(a[1])
            k=k+'@'+a[1]
            # print(k)
            l.add(k)
        # print(l)
        return len(l)
        
# ["test.email+alex@leetcode.com","test.email.leet+alex@code.com"]