class Solution:
    def findWords(self, board: list[list[str]], words: list[str]) -> list[str]:
        root = {}
        for word in words:
            node = root
            for ch in word:
                node = node.setdefault(ch, {})
            node["$"] = word
        
        rows, cols = len(board), len(board[0])
        answer = []

        def dfs(r, c, parent):
            ch = board[r][c]
            if ch not in parent:
                return
            node = parent[ch]

            if "$" in node:
                answer.append(node.pop("$"))
            
            board[r][c] = "#"
            for dr, dc in ((1,0), (0,1), (-1,0), (0, -1)):
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols:
                    dfs(nr, nc, node)
            board[r][c] = ch

            if not node:
                del parent[ch]
        
        for r in range(rows):
            for c in range(cols):
                dfs(r, c, root)
        
        return answer