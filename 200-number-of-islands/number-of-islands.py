class Solution(object):
    def numIslands(self, grid):
        """
        :type grid: List[List[str]]
        :rtype: int
        """
        r,c = len(grid),len(grid[0])
        def dfs(row,col):
            if -1 in (row, col) or row == r or col == c or grid[row][col] == "0":
                return
            grid[row][col] = "0"
            dfs(row - 1, col)
            dfs(row, col - 1)
            dfs(row + 1, col)
            dfs(row, col + 1)
        count = 0    
        for i in range(r):
            for j in range(c):
                if grid[i][j] == "1":
                    count+=1
                    dfs(i,j)
        return count