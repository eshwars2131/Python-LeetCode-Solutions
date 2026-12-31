class Solution:
    def isValidSudoku(self, board):
        seen = set()
        for r in range(9):
            for c in range(9):
                value = board[r][c]
                if value == ".":
                    continue
                row = "row " + str(r) + " " + value
                col = "col " + str(c) + " " + value
                box = "box " + str(r // 3) + str(c // 3) + " " + value
                if row in seen or col in seen or box in seen:
                    return False
                seen.add(row)
                seen.add(col)
                seen.add(box)
        return True
