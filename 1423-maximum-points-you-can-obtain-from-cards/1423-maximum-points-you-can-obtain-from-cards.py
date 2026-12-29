class Solution:
    def maxScore(self, cardPoints: list[int], k: int) -> int:
        lsum=0
        rsum=0
        for i in range(k):
            lsum+=cardPoints[i]
        maxsum=lsum
        rindex=len(cardPoints)-1
        for i in range(k-1,-1,-1):
            lsum-=cardPoints[i]
            rsum+=cardPoints[rindex]
            rindex-=1
            maxsum=max(maxsum,lsum+rsum)
        return maxsum


















        # lsum=0
        # rsum=0
        # maxisum=0
        # for i in range(k):
        #     lsum=lsum+cardPoints[i]
        # maxisum=lsum
        # n=len(cardPoints)
        # rindex=n-1
        # for i in range(k-1,-1,-1):
        #     lsum=lsum-cardPoints[i]
        #     rsum=rsum+cardPoints[rindex]
        #     rindex=rindex-1
        #     maxisum=max(maxisum,lsum+rsum)
        # return maxisum
        # lsum=0
        # rsum=0
        # for i in range(k):
        #     lsum+=cardPoints[i]
        # maxsum=lsum
        # rindex=len(cardPoints)-1
        # for i in range(k-1,-1,-1):
        #     lsum-=cardPoints[i]
        #     rsum+=cardPoints[rindex]
        #     rindex-=1
        #     maxsum=max(maxsum,lsum+rsum)
        # return maxsum


        