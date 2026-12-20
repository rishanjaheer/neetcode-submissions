class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        #hashmap maps num to its frequency
        #array of buckets and based on its frequency the num gets placed into a bucket
        #iterate backwards from the end of the array of buckets until you reach k elements in the result

        res = []
        hashmap = {}
        freq = [[] for i in range(len(nums) + 1)]

        for num in nums:
            hashmap[num] = hashmap.get(num, 0) + 1

        for num, count in hashmap.items():
            freq[count].append(num)

        for i in range(len(freq) - 1, -1, -1):
            for n in freq[i]:
                res.append(n)
                if len(res) == k:
                    return res