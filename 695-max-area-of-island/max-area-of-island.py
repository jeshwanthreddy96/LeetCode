class Solution(object):
    def maxAreaOfIsland(self, grid):
        r,c = len(grid),len(grid[0])
        def dfs(row,col):
            if -1 in (row, col) or row == r or col == c or grid[row][col] == 0:
                return 0
            grid[row][col] = 0
            return ( 1 + dfs(row - 1, col) + dfs(row, col - 1) + dfs(row + 1, col) + dfs(row, col + 1) )
        max_a = 0    
        for i in range(r):
            for j in range(c):
                if grid[i][j] == 1:
                    max_a = max(max_a,dfs(i,j))
        return max_a