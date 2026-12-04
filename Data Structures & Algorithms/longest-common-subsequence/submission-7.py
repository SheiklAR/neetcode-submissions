class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        
        s1, s2 = text1, text2

        # if len(text1) < len(text2):
        #     s1, s2 = text1, text2
        # else:
        #     s2, s1 = text1, text2
        

        

        # res = 0
        # return dfs(0,0)

        dp = [[0] * (len(s2) + 1) for _ in range(len(s1) + 1)]

        for i in range(len(s1) - 1, -1, -1):
            for j in range(len(s2) - 1, -1, -1):
                if s1[i] == s2[j]:
                    dp[i][j] = 1 + dp[i+1][j+1]
                else:
                    dp[i][j] = max(dp[i+1][j], dp[i][j+1])
        
        return dp[0][0]
        
        
        

