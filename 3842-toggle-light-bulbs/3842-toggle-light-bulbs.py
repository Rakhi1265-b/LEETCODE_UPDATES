class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        bulbs.sort()
        k=[]
        for i in range(len(bulbs)):
            if bulbs.count(bulbs[i])%2!=0 and bulbs[i] not in k:
                k.append(bulbs[i])
        return k