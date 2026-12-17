class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        #can't have a product variable and divide by each num to find the value for that num
        #can't compute the product for the other numbers for each num bc too inefficient

        res = [1] * len(nums)
        
        prefix = 1
        postfix = 1

        #prefix
        for i in range(len(nums)):
            res[i] = prefix
            prefix *= nums[i]

        #postfix
        for i in range(len(nums) - 1, -1, -1):
            res[i] *= postfix
            postfix *= nums[i]

        return res
