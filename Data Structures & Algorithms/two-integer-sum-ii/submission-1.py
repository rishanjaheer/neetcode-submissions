class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        
        #[1, 2, 3, 4], target = 3
        #check the sum of 1 + 4, if it's bigger than the target, then it can't be 4 because adding the smallest number in the list still gives a sum higher than the target
        #if the sum was less than the target, then it can't be 1 because adding the biggest number in the list still gives a sum lower than the target
        #so if numbers[i] + numbers[j] > target, then j -= 1
        #   if numbers[i] + numbers[j] < target, then i += 1
        #   if numbers[i] + numbers[j] == target, then return [i, j]

        i, j = 0, len(numbers) - 1
        while i < j:
            if numbers[i] + numbers[j] > target:
                j -= 1
            elif numbers[i] + numbers[j] < target:
                i += 1
            else:
                return [i + 1, j + 1]

        