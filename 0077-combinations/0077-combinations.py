class Solution:
    def combine(self, n: int, k: int) -> list[list[int]]:
        # if k == 1:
            # return [i for i in range(1, n+1)]
        result = []
        def dfs(start: int, path:list):

            if len(path) == k:
                result.append(path[:])
                return
            
            for i in range(start, n+1):
                path.append(i)
                dfs(i + 1, path)
                path.pop()
        
        dfs(1, [])

        return result