class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        #division between integers truncate to 0:
            # int(a / b)

        stack = []

        #go through the tokens, add it to the stack if it's not an operator
        #when an operator is reached, pop the two top elements in the stack, compute the operation and add the result back to the stack
        #return the one element left in the stack (convert to int)

        for t in tokens:
            if t == '+':
                stack.append(int(stack.pop()) + int(stack.pop()))
            elif t == '-':
                first = int(stack.pop())
                second = int(stack.pop())
                stack.append(second - first)
            elif t == '*':
                stack.append(int(stack.pop()) * int(stack.pop()))
            elif t == '/':
                first = int(stack.pop())
                second = int(stack.pop())
                stack.append(int(second / first))
            else:
                stack.append(t)

        return int(stack[-1])