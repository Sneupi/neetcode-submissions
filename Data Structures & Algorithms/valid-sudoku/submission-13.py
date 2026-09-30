class Solution:
    def isValidSudoku(self, board: list[list[str]]) -> bool:
        # Conditions:
        # 1. For each row, if count any cell > 1: return False
        # 2. For all cells, if count cell in col > 1: return False
        # 3. For all cells, if count cell in box > 1: return False

        col_cells = set()
        box_cells = set()
        for row in range(9):
            
            row_cells = set()
            for col in range(9):
                if board[row][col] == ".": continue

                cell = int(board[row][col])

                if cell in row_cells:
                    return False
                row_cells.add(cell)

                if (cell,col) in col_cells:
                    return False
                col_cells.add((cell,col))

                box = ((col // 3), (row // 3))
                if (cell,box) in box_cells:
                    return False
                box_cells.add((cell,box))

        return True