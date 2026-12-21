class Solution(object):
    def orangesRotting(self, grid):
        m, n = len(grid), len(grid[0])
        self.time = 2

        def dfs(r, c):
            if (
                -1 in (r, c)
                or r == m
                or c == n
                or grid[r][c] == 0
                or (1 < grid[r][c] < self.time)
            ):
                return

            grid[r][c] = self.time
            self.time += 1
            dfs(r - 1, c)
            dfs(r, c - 1)
            dfs(r + 1, c)
            dfs(r, c + 1)
            self.time -= 1

        for i in range(m):
            for j in range(n):
                if grid[i][j] == 2:
                    dfs(i, j)

        ans = 2
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1:
                    return -1
                ans = max(ans, grid[i][j])

        return ans - 2