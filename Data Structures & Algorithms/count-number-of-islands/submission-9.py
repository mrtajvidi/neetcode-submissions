class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        numIslands = 0
        directions = [ [1, 0], [-1, 0], [0, 1], [0, -1]]

        def dfs(i, j):
            if i >= ROWS or i < 0 or j >= COLS or j < 0 or grid[i][j] != "1": 
                return
            
            grid[i][j] = -1
            for r, c in directions: 
                dfs(i + r, j + c)         

        for i in range(ROWS):
            for j in range(COLS): 
                if grid[i][j] == "1":
                    dfs(i, j)
                    numIslands += 1

        return numIslands
