class Solution:
    def frequencySort(self, nums: list[int]) -> list[int]:
        f={}
        for i in nums:
            if i in f:
                f[i]+=1
            else:
                f[i]=1
        nums.sort(key=lambda x:(f[x],-x))
        return nums















        # f={}
        # for i in nums:
        #     if i in f:
        #         f[i]+=1
        #     else:
        #         f[i]=1
        # nums.sort(key=lambda x:(f[x],-x))
        # return nums
                


        # freq = {}

        # # Count frequency
        # for x in nums:
        #     freq[x] = freq.get(x, 0) + 1

        # # Get unique elements
        # arr = list(freq.keys())

        # # Manual sorting
        # for i in range(len(arr)):
        #     for j in range(i + 1, len(arr)):
        #         if (freq[arr[i]] > freq[arr[j]] or
        #         (freq[arr[i]] == freq[arr[j]] and arr[i] < arr[j])):

        #             arr[i], arr[j] = arr[j], arr[i]

        # # Build result
        # result = []

        # for x in arr:
        #     for _ in range(freq[x]):
        #         result.append(x)

        # return result
    #     freq = {}

    # # Count frequency
    #     for i in nums:
    #         if i in freq:
    #             freq[i] += 1
    #         else:
    #             freq[i] = 1

    #     # Sort based on frequency and value
    #     nums.sort(key=lambda x: (freq[x], -x))

    #     return nums



        
        