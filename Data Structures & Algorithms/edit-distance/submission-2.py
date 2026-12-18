class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        
        dp = {}

        def dfs(i: int, j: int) -> int:
            if (i, j) in dp:
                return dp[(i, j)]

            if j >= len(word2):
                return max(0, len(word1) - i)
            
            if i >= len(word1):
                return len(word2) - j
                
                
            res = float('inf')

            if word1[i] == word2[j]:
                res = min(res, dfs(i+1, j+1))

            else:
                res = min(res, 1 + min(dfs(i, j+1), dfs(i+1, j+1), dfs(i+1, j)))
            
            dp[(i, j)] = res
            return dp[(i, j)]

        return dfs(0, 0)
