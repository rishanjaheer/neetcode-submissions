class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        #hashmap which stores the characters and frequency of each character
        #do this for s and t, check if the hashmaps are equal to each other

        s_map = {}
        t_map = {}

        for ch in s:
            s_map[ch] = s_map.get(ch, 0) + 1

        for ch in t:
            t_map[ch] = t_map.get(ch, 0) + 1

        return s_map == t_map