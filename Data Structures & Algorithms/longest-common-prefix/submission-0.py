class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        word = strs[0]
        res = ""

        shortest = word
        for string in strs:
            if len(string) < len(shortest):
                shortest = string

        i = 0
        while i < len(shortest):
            for string in strs:
                if string[i] != word[i]:
                    return res

            res += word[i]
            i += 1
            #i < length of shortest string:
            #go through every string and check the string[i] position letter to see if it matches word[i]
            #if there is a mismatch at any point return res
            #if it goes through the whole for loop, add that letter to res



        return res