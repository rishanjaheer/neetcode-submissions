class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        #keep adding to a stack until a symbol is seen
        #when a symbol is seen, determine what it does, pop the two recent numbers off of the stack and add the result to the stack
        #return the integer in the stack or stack[0]

        #["1","2","+","3","*","4","-"]

        #stack = ]

        #first = -132, second = 6

        stack = []
        operators = ['+', '-', '*', '/']

        for token in tokens:
            if token in operators:
                first = int(stack.pop())
                second = int(stack.pop())

                if token == '+':
                    stack.append(first + second)
                elif token == '-':
                    stack.append(second - first)
                elif token == '*':
                    stack.append(first * second)
                else:
                    stack.append(int(second / first))
            else:
                stack.append(token)

        return int(stack[0])

