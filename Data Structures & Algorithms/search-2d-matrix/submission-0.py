class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        #run binary search on the first column values and stop at

        for i in range(len(matrix)):
            for j in range(len(matrix[i])):
                if matrix[i][j] == target:
                    return True
        
        return False