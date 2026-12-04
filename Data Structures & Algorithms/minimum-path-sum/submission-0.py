class Solution:
    def minPathSum(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])

        last_row = ROWS - 1
        last_col = COLS - 1

        for c in range(last_col-1, -1, -1):
            grid[last_row][c] += grid[last_row][c+1]
        
        for r in range(last_row-1, -1, -1):
            grid[r][last_col] += grid[r+1][last_col]
        

        for r in range(last_row-1, -1, -1):
            for c in range(last_col-1, -1, -1):
                grid[r][c] += min(grid[r+1][c], grid[r][c+1])
        
        return grid[0][0]
