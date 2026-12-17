class Solution:
    def stoneGameII(self, piles: List[int]) -> int:
        dp = {}


        def dfs(j, m, isAlice):
            if (j, m, isAlice) in dp:
                return dp[(j, m , isAlice)]

            if j >= len(piles):
                return 0
            

            res = float('-inf') if isAlice else float('inf')
            curr_sum = 0


            for i in range(j, min(j + (2*m), len(piles))):
                curr_sum += piles[i]
                if isAlice:
                    res = max(
                        res, 
                        curr_sum + dfs(i + 1, max(m, i-j+1), not isAlice
                        ))
                else:
                    res = min(
                        res,
                        dfs(i + 1, max(m, i-j+1), not isAlice
                        ))
            
            dp[(j, m, isAlice)] = res
            return res
        
        return dfs(0, 1, True)