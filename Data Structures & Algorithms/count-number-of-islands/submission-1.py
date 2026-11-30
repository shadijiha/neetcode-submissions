class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])


        result = 0
        visited = set()

        def dfs(r, c):
            nonlocal result
            if r not in range(ROWS) or c not in range(COLS) or grid[r][c] == "0":
                return
            if (r, c) in visited:
                return

            visited.add((r, c))
            dfs(r + 1, c)
            dfs(r - 1, c)
            dfs(r, c + 1)
            dfs(r, c - 1)

        for i in range(ROWS):
            for j in range(COLS):
                if grid[i][j] == "1" and (i, j) not in visited:
                    result += 1
                    dfs(i, j)
        
        return result