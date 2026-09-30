class Solution:
    def isValidSudoku(self, board: list[list[str]]) -> bool:
        col_dups = set()
        box_dups = set()

        for row in range(9):
            row_dups = set()
            for col in range(9):
                cell = board[row][col]

                if cell == ".":
                    continue

                if cell in row_dups:
                    return False
                row_dups.add(cell)

                col_key = (col, cell)
                if col_key in col_dups:
                    return False
                col_dups.add(col_key)

                box_key = (row // 3, col // 3, cell)
                if box_key in box_dups:
                    return False
                box_dups.add(box_key)

        return True