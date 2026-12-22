class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = []
        nums.sort()

        #go through index and num in enumerate(nums)
        #if the i > 0 and the current num is equal to the one before it in nums: then go on to the next number in nums because no duplicates
        #then do the two pointer algo for sorted array with l, r pointers
        #when found, append the triplet to result array and update the pointers
        #after the update while the current l is still the same as the previous l, increment l
        #return res at the end

        for i, num in enumerate(nums):
            if i > 0 and num == nums[i - 1]:
                continue
            l, r = i + 1, len(nums) - 1
            while l < r:
                three_sum = num + nums[l] + nums[r]
                if three_sum > 0:
                    r -= 1
                elif three_sum < 0:
                    l += 1
                else:
                    res.append([num, nums[l], nums[r]])
                    l += 1
                    r -= 1
                    while l < r and nums[l] == nums[l - 1]:
                        l += 1
        
        return res






