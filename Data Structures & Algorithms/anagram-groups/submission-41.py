class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        #make a count array for each string, then add it to the hashmap by appending it to the list of values for that specific count key
        #make a hashmap (tuple(count)) -> list of values

        freq = defaultdict(list)

        for s in strs:
            count = [0] * 26
            for ch in s:
                count[ord(ch) - ord('a')] += 1

            freq[tuple(count)].append(s)

        return list(freq.values())