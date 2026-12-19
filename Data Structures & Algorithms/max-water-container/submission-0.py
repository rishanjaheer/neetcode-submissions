class Solution:
    def maxArea(self, heights: List[int]) -> int:
        #left pointer at 0, right pointer at end of array
        #calculate area (width = indice diff and height = smallest of the two)
        #move pointer that's shorter because that one is capped


        l, r = 0, len(heights) - 1
        maximum = 0
        while l < r:
            area = (r - l) * min(heights[l], heights[r])
            maximum = max(area, maximum)
            if heights[l] <= heights[r]:
                l += 1
            else:
                r -= 1

        return maximum
        