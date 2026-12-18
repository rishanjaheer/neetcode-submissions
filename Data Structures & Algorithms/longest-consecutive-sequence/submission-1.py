class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        elems = set()
        for n in nums:
            elems.add(n)
        
        largest_count = 0
        for n in nums:
            if n - 1 in elems: #looking for the possible starts only
                continue
            count = 1
            while n + 1 in elems:
                count += 1
                n += 1
            if count > largest_count:
                largest_count = count;

        return largest_count
            
            
