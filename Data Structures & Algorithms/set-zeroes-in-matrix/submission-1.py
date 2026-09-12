class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        rows = len(matrix)
        cols = len(matrix[0])

        new_matrix = [[matrix[r][c] for c in range(cols)] for r in range(rows)]

        for r in range(rows):
            for c in range(cols):
                if matrix[r][c] == 0:
                    
                    for col in range(cols):
                        new_matrix[r][col] = 0

                    for row in range(rows):
                        new_matrix[row][c] = 0


        for r in range(rows):
            for c in range(cols):
                matrix[r][c] = new_matrix[r][c]
        # for r in range(rows):
        #     for c in range(cols):
        #         matrix[r][c] = mark[r][c]
        
        
        