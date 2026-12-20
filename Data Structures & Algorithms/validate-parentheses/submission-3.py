class Solution:
    def isValid(self, s: str) -> bool:
        #put the open type brackets in a stack
        #if you see a close type bracket, look at the top of the stack -> if it matches then pop it off the stack, if it doesn't return false
        opens = ['(', '{', '[']
        closes = [')', '}', ']']
        brackets = {
            ")": "(",
            "}": "{",
            "]": "["
        }

        stack = []
        for ch in s:
            if ch in opens:
                stack.append(ch)
            elif ch in closes:
                if stack and brackets.get(ch) == stack[-1]:
                    stack.pop()
                else:
                    return False

        if len(stack) == 0:
            return True
        return False

        
    