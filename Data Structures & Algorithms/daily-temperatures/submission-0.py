class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res = [0] * len(temperatures)
        stack = [] #will store [temperature, index] pairs

        #monotonic decreasing stack

        #pop from the stack, append to result the index - index of the popped one.

        #stack = [[38, 1]]
        #res = [1, 0, 1, 0, 0, 0, 0]
        #popTemp = 30   
        #popIndex = 2

        for i, t in enumerate(temperatures):
            while stack and t > stack[-1][0]:
                popTemp, popIndex = stack.pop()
                res[popIndex] = i - popIndex
            stack.append([t, i])

        return res