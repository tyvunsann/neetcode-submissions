class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # You are given a `9x9` Sudoku board `board`. A Sudoku board is valid if the following rules are followed.

        # Each row must contain the digits 1-9 without duplicates.
        # Each column must contain the digits 1-9 without duplicates.
        # Each of the nine 3 x 3 sub-boxes of the grid must contain the digits 1-9 without duplicates.

        # Check the row
        for row in range(9):
            seen = set()
            for i in range(9):
                # Continue if there is no digit
                if board[row][i] == ".":
                    continue
                # Return false if there is a duplicate
                if board[row][i] in seen:
                    return False
                # Add to seen
                seen.add(board[row][i])
        
        # Check the col
        for col in range(9):
            seen = set()
            for i in range(9):
                if board[i][col] == ".":
                    continue
                if board[i][col] in seen:
                    return False
                seen.add(board[i][col])

        for square in range(9):
            seen = set()
            for i in range(3):
                for j in range(3):
                    row = (square//3) * 3 + i
                    col = (square % 3) * 3 + j
                    if board[row][col] == ".":
                        continue
                    if board[row][col] in seen:
                        return False
                    seen.add(board[row][col])
        return True