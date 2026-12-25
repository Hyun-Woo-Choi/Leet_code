class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        x = len(grid[0])
        y = len(grid)
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

        def check_fresh():
            for loc_y in range(y):
                for loc_x in range(x):
                    if grid[loc_y][loc_x] == 1:
                        return False
            return True

        def find_rotten():
            temp = []
            for loc_y in range(y):
                for loc_x in range(x):
                    if grid[loc_y][loc_x] == 2:
                        temp.append((loc_y, loc_x))
            return temp

        answer = 0
        while not check_fresh():
            rottens = find_rotten()
            changed = False  # 이번 분에 새로 썩은 게 있는지 체크

            for ry, rx in rottens:
                for dy, dx in directions:
                    ny, nx = ry + dy, rx + dx
                    if 0 <= ny < y and 0 <= nx < x and grid[ny][nx] == 1:
                        grid[ny][nx] = 2
                        changed = True

            # 더 이상 썩을 오렌지가 없는데 싱싱한 게 남아있다면 불가능(-1)
            if not changed:
                return -1

            answer += 1

        return answer