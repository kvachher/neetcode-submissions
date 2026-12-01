class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = [set() for _ in range(9)]
        cols = [set() for _ in range(9)]
        boxes = [set() for _ in range(9)]

        for i in range(9):
            for j in range(9):
                val = board[i][j]
                if val == '.':
                    continue

                b = (i // 3) * 3 + (j // 3)  # box index 0 to 8

                if val in rows[i] or val in cols[j] or val in boxes[b]:
                    return False

                rows[i].add(val)
                cols[j].add(val)
                boxes[b].add(val)

        return True