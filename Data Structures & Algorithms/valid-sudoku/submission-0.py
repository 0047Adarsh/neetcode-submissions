class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        
        rows = len(board)
        cols = len(board[0])

        for row in range(rows):
            seen = {}
            for col in range(cols):
                value = board[row][col]

                if value == ".":
                    continue

                if value in seen:
                    return False
                else:
                    seen[value] = 1
    
        for col in range(cols):
            seen = {}
            for row in range(rows):
                value = board[row][col]

                if value == ".":
                    continue

                if value in seen:
                    return False
                else:
                    seen[value] = 1

        for square in range(rows):
            new_seen = {}
            for row in range(3):
                for col in range(3):
                    n_row = (square // 3) * 3 + row
                    n_col = (square % 3) * 3 + col

                    value = board[n_row][n_col]

                    if value == ".":
                        continue

                    if value in new_seen:
                        return False

                    new_seen[value] = 1

           
        return True