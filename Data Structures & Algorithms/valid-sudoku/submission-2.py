class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for i in range(9):
            row = set()
            for j in range(9):
                if board[i][j] in row and board[i][j] != ".":
                    return False
                row.add(board[i][j])

        for j in range(9):
            col = set()
            for i in range(9):
                if board[i][j] in col and board[i][j] != ".":
                    return False
                col.add(board[i][j])

        squares = defaultdict(list)

        for i in range(9):
            for j in range(9):
                squares[(i // 3, j // 3)].append(board[i][j])
                
        for k, nums in squares.items():
            box = set()
            for n in nums:
                if n in box and n != ".":
                    return False
                box.add(n)

        return True












