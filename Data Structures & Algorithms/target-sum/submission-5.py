class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        dp = {}
        
        def dfs(i, total):
            # print(i, total)
            if (i, total) in dp:
                return dp[(i, total)]

            
            
            if i == len(nums):
                if total == target:
                    return 1
                else:
                    return 0
            
            # print('here')
            dp[(i,total)] =(
                dfs(i+1, total + nums[i]) +
                dfs(i+1, total - nums[i])
            ) 

            # print(dp[(i, total)])
            return dp[(i, total)]
        

        return dfs(0, 0)





        