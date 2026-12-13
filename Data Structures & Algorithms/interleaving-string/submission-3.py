class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        dp = {}
        if len(s1) + len(s2) != len(s3):
            return False
        
        def dfs(i, j):
            if (i, j) in dp:
                return dp[(i, j)]

            if i + j >= len(s3):
                return True
            
            k = i + j

            res1, res2 = False, False

            if i < len(s1):
                if s1[i] == s3[k]:
                    res1 = dfs(i+1, j)

            if j < len(s2):
                if s2[j] == s3[k]:
                    res2 = dfs(i, j+1)
            
            dp[(i, j)] = res1 or res2
            
            return dp[(i, j)]

            # base case


        return dfs(0, 0)
