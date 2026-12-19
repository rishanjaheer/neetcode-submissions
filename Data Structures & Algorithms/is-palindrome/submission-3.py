class Solution:
    def isPalindrome(self, s: str) -> bool:
        string = ""

        for ch in s:
            if ch.isalnum():
                string += ch

        lower = string.lower()
        print(lower)

        i, j = 0, len(lower) - 1

        while i < j:
            if lower[i] != lower[j]:
                return False
            i += 1
            j -= 1

        return True