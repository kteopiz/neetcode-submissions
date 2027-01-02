class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        # (mn)(4^w)
        # mn for looping the matrix
        # 4 wc choices for letter; max depth being len of word
        # len(word) == w

        # SC
        # O(w) -> set of coordinates
        ROWS, COLS = len(board), len(board[0])

        if len(word) > ROWS * COLS:
            return False
        
        def bfs(used, idx, r, c):
            if (
                r > ROWS - 1 or 
                r < 0 or
                c < 0 or
                c > COLS - 1 or
                # word[idx] != board[r][c] or
                (r,c) in used
                ):
                return False
            else:
                if word[idx] == board[r][c]:
                    used.add((r,c))
                    return (
                        len(used) == len(word) or
                        bfs(used.copy(), idx + 1, r + 1, c) or
                        bfs(used.copy(), idx + 1, r - 1, c) or
                        bfs(used.copy(), idx + 1, r, c + 1) or
                        bfs(used.copy(), idx + 1, r, c - 1)
                    )
                else:
                    return False

        for r in range(ROWS):
            for c in range(COLS):
                cur = board[r][c]
                if cur == word[0]:
                    found = bfs(set(), 0, r, c)
                    if found:
                        return True
        return False
                        



