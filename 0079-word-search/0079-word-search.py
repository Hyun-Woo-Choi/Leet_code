class Solution:
    def exist(self, board: list[list[str]], word: str) -> bool:
        
        rows, cols = len(board), len(board[0])

        def dfs(y, x, i):
            if not (0 <= y < rows and 0 <= x < cols) or board[y][x] != word[i]:
                return False
            
            if i == len(word) - 1:
                return True
            
            board[y][x] = "#"
            found = (
                dfs(y + 1, x, i + 1)
                or 
                dfs(y - 1, x, i + 1)
                or
                dfs(y, x + 1, i + 1)
                or 
                dfs(y, x - 1, i + 1)
            )
            board[y][x] = word[i]
            return found
        
        for y in range(rows):
            for x in range(cols):
                if dfs(y, x, 0):
                    return True
        return False
        