class Solution:
    def isValid(self, s: str) -> bool:
        #use a stack for this

        stack = []
        
        opens = ['(', '{', '[']
        closes = [')', '}', ']']
        brackets = {
            ')': '(',
            '}': '{',
            ']': '['
        }

        for bracket in s:
            if bracket in opens:
                stack.append(bracket)
            else:
                if len(stack) == 0 or stack[-1] != brackets[bracket]:
                    return False
                stack.pop()

        
        if stack:
            return False
        return True
