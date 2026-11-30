class Solution:
    def integerBreak(self, n: int) -> int:
        dp = {}
        
        def dfs(sum_, prod):
            if sum_ in dp:
                return dp[sum_] * prod

            if sum_ == 0:
                return prod
            
            if sum_ < 0:
                return 0

            res = float('-inf')
            for i in range(1, (n // 2) + 1):
                res = max(dfs(sum_ - i, prod * i), res)
            
            dp[sum_] = res
            return res
        
        
        res = 0
        for i in range(1, n):
            
            res = max(dfs(n-i, i), res, i)
            # dp[i] = max(dfs(n-i, i), i)
            # print(i, dfs(n-i, i))
        
        print(dp)
        return res
        
        

        