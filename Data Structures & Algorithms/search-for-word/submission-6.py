class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        for r in range(len(board)):
            for c in range(len(board[0])):
                found = self.dfs(board, word, set(), r, c, 0)
                if found:
                    return True
        return False
    
    def dfs(self, board, word, used, r, c, idx):
        if r < 0 or c < 0 or r >= len(board) or c >= len(board[0]):
            return False
        
        if word[idx] != board[r][c] or (r,c) in used:
            return False
        
        # Must go after letter check to assert we are at last idx and cur letter is last letter of word
        if len(word) == idx + 1:
            return True

        
        # if len(word) == idx + 1:
        #     return True
        
        used.add((r,c))

        found = (
            self.dfs(board, word, used, r + 1, c, idx + 1) or
            self.dfs(board, word, used, r - 1, c, idx + 1) or
            self.dfs(board, word, used, r, c + 1, idx + 1) or 
            self.dfs(board, word, used, r, c - 1, idx + 1)
        )

        used.remove((r,c))
        return found
        
