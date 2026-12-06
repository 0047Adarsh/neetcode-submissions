class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        
        rows = len(board)
        cols = len(board[1])

        r_check = defaultdict(list)
        c_check = defaultdict(list)
        sq_check = defaultdict(list)

        for row in range(rows):           
            for col in range(cols):

                r_value = board[row][col]
                c_value = board[col][row]
                sq_value = board[row][col]

                if r_value != ".":
                    if r_value in r_check[row]:
                        return False
                    r_check[row].append(r_value)

                if c_value != ".":
                    if c_value in c_check[row]:
                        return False
                    c_check[row].append(c_value)

                if sq_value != ".":
                    if sq_value in sq_check[(row//3, col//3)]:
                        return False
                    sq_check[(row//3, col//3)].append(sq_value)
                 
        return True