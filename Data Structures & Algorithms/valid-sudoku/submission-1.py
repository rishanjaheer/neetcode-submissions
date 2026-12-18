class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        hashmap = defaultdict(list)

        #match each of the nums in a box to the same key
        for i in range(9):
            for j in range(9):
                r = i // 3
                c = j // 3
                hashmap[(f"{r}{c}")].append(board[i][j])

        for k, nums in hashmap.items():
            box = set()
            for num in nums:
                if num in box and num != ".":
                    return False
                box.add(num)

        #check rows
        for i in range(9):
            row = set()
            for j in range(9):
                if board[i][j] in row and board[i][j] != ".":
                    return False
                row.add(board[i][j])

        #check cols
        for i in range(9):
            col = set()
            for j in range(9):
                if board[j][i] in col and board[j][i] != ".":
                    return False
                col.add(board[j][i])

        return True
                

        #check 3x3 sub boxes
        #go through each row in a box and check for duplicates
        
