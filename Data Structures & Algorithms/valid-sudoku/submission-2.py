class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # iterate rows - iterate columns - iterate boxes
        # Key: (r // 3, c // 3)
            # uses floor division 0, 1, 2 --> 0
        # Time: O(n^2)
        rows = defaultdict(set)
        cols = defaultdict(set)
        boxes = defaultdict(set)

        for r in range(9):
            for c in range(9):
                item = board[r][c]
                if item == ".":
                    continue
                # check if exists in current rows/cols or 3/3 boxes
                if (item in rows[r]) or (item in cols[c]) or (item in boxes[(r // 3, c // 3)]):
                    return False
                rows[r].add(item)
                cols[c].add(item)
                boxes[(r // 3, c // 3)].add(item)
        return True
