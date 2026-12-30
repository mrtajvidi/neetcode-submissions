class Solution:
    def islandPerimeter(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        visit = set()

        def dfs(r, c):

            if r >= ROWS or r < 0 or c >= COLS or c < 0 or grid[r][c] == 0: 
                return 1

            if (r, c) in visit:
                return 0
            
            visit.add((r, c))
            perim = dfs(r + 1, c) + dfs(r, c + 1) + dfs(r - 1, c) + dfs(r, c - 1)
            return perim           
            
        
        for i in range(ROWS):
            for j in range(COLS):
                if grid[i][j]:
                    return dfs(i, j)
                
        return 0
            
        

            
