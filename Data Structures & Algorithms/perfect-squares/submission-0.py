class Solution:
    def numSquares(self, n: int) -> int:
        # 1,4,16,25  100

        # 1 2 3 4 5 6
        nums = []

        # after building perfect squares <= n
        sq = 1
        
        while sq*sq <= n:
            nums.append(sq*sq)
            sq += 1



        dp = [float('inf')] * (n+1)
        dp[0] = 0
        

        for i in range(1, n+1):
            for num in nums:
                dp[i] = min(dp[i], 1 + dp[i-num])
        
        return dp[-1]

