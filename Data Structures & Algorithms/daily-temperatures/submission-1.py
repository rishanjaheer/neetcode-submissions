class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        #monotonic decreasing stack
        #put the temps into the stack until the stack isn't empty and the current temperature is warmer than the top of the stack
        #when this happens we're going to update the results array with the difference in indices between the current temp and the popped temp

        res = [0] * len(temperatures)
        stack = [] #stores temp, i pairs

        for i, t in enumerate(temperatures):
            while stack and t > stack[-1][0]:
                popTemp, popIndex = stack.pop()
                res[popIndex] = i - popIndex
            stack.append([t, i])
        return res
