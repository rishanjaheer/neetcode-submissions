class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        pairs = [[p, s] for p, s in zip(position, speed)]

        stack = []

        #go through the pairs in reverse sorted order
        #if the stack's length is 2 or greater, then:
            #check if stack[-1] (one behind) reaches the target in less time than stack[-2] (the one after). if it is then pop the one behind because it reaches the target at the same time and this takes off one of the fleets.
        #if it's not then:
            #append to the stack the time it takes for that pair to get to the target -> (target - position) / speed

        for p, s in sorted(pairs)[::-1]:
            stack.append((target - p) / s)
            if len(stack) >= 2 and stack[-1] <= stack[-2]:
                stack.pop()

        return len(stack)


            