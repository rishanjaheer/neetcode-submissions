class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        #run binary search on the first column values and stop at

        for i in range(len(matrix)):
            if target > matrix[i][-1]:
                continue

            l, r = 0, len(matrix[i])
            while l <= r:
                mid = (l + r) // 2
                if target > matrix[i][mid]:
                    l = mid + 1
                elif target < matrix[i][mid]:
                    r = mid - 1
                else:
                    return True

            return False

        return False

            
            