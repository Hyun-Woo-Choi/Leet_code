class Solution:
    def numIslands2(self, m: int, n: int, positions: list[list[int]]) -> list[int]:

        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        parent = {}
        size = {}

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x] 
            return x
        
        def union(a,b):
            ra, rb = find(a), find(b)
            if ra == rb:
                return False
            if size[ra] < size[rb]:
                ra, rb = rb, ra
            parent[rb] = ra
            size[ra] += size[rb]
            return True
        
        land = 0
        result = []
        
        for x, y in positions:
            if (x,  y) not in parent:
                parent[(x, y)] = (x, y)
                size[(x, y)] = 1
                land += 1

                for dx, dy in directions:
                    neighbor = (x + dx, y + dy)
                    if neighbor in parent and union((x, y), neighbor):
                        land -= 1
                
            result.append(land)
        
        return result