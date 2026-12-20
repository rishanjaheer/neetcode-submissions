class Solution:
    def maxArea(self, heights: List[int]) -> int:
        #go through the heights with left and right pointer
        #calculate area and update largest pointer
        #move pointer with shorter height

        i, j = 0, len(heights) - 1
        largest = 0
        while i < j:
            area = (j - i) * min(heights[j], heights[i])
            largest = max(area, largest)
            if (heights[i] <= heights[j]):
                i += 1
            else:
                j -= 1

        return largest