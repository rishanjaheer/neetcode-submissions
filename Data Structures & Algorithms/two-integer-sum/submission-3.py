class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        #store each num in hashmap, with num: index
        #for each num, compute target - num, check if that's in the hashmap
        #res is the (num's index, diff's index);

        hashmap = {}

        for i, num in enumerate(nums):
            diff = target - num
            if diff in hashmap:
                return [hashmap.get(diff), i]

            hashmap[num] = i

