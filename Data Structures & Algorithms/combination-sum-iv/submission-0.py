class Solution:
    def combinationSum4(self, nums: List[int], target: int) -> int:
        dp = {}

        def dfs(sum_):
            if sum_ > target:
                return 0
            if sum_ in dp:
                return dp[sum_]
        
            if sum_ == target:
                return 1


            res = 0
            for n in nums:
                # print('here')
                res += dfs(sum_+n)
            
            if sum_ not in dp:
                dp[sum_] = 0
            dp[sum_] += res
            return dp[sum_]

        
        res = 0

        print(dp)
        for num in nums:
            res += dfs(num)
        
        return res
            