class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        #hashmap for each to count the characters and its frequency

        s_map = Counter(s)
        t_map = Counter(t)

        return s_map == t_map