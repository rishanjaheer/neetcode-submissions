class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        longest = []

        hashset = set()
        for n in nums:
            hashset.add(n)

        print(hashset)

        for n in nums:
            if n - 1 not in hashset:
                seq = []
                seq.append(n)
                while n + 1 in hashset:
                    seq.append(n + 1)
                    n += 1

                if len(seq) > len(longest):
                    longest = seq

                
        return len(longest)
                    

        #iterate through nums 
    