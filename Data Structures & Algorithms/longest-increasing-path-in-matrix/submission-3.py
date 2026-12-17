class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        ROWS, COLS  = len(matrix), len(matrix[0])
        

        dirs = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        visited = set()
        dp = {}


        def dfs(r,c):
            # if (r, c) in visited:
            #     return 0

            if (r,c) in dp:
                return dp[(r, c)] 
            
            res = 0
            visited.add((r, c))
            for i,j in dirs:
                row = r + i
                col = c + j
                
                if 0 <= row < ROWS and 0 <= col < COLS and matrix[row][col] > matrix[r][c]:
                    res = max(res,  dfs(row, col))
            
            dp[(r, c)] = 1 + res
            visited.remove((r, c))
            
            return dp[(r, c)]
        
        
        ans = 0
        for i in range(ROWS):
            for j in range(COLS):
                ans = max(ans, dfs(i, j))
                # print(ans)
        
        return ans
            