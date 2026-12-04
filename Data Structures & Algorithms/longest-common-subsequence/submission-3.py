class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        
        s1, s2 = None, None

        if len(text1) < len(text2):
            s1, s2 = text1, text2
        else:
            s2, s1 = text1, text2
        
        dp = {}
        
        def dfs(i1, i2):
            if (i1, i2) in dp:
                return dp[(i1, i2)]

            if i1 >= len(s1) or i2 >= len(s2):
                return 0

            res = 0
            for j in range(i1, len(s1)):
                for k in range(i2, len(s2)):
                    
                    if s1[j] == s2[k]:
                        dp[(j, k)] = 1 + dfs(j+1, k+1)
                        res = max(res, dp[(j, k)])
                    else:
                        dp[(j, k)] = max(dfs(j, k+1), dfs(j +1, k))

                    # if s1[j] == s2[k]:
                    #     res = max(res, 1 + dfs(j+1, k+1))
            
            dp[(i1, i2)] = res
            return res
        

        res = 0
        for i1 in range(len(s1)):
            for i2 in range(len(s2)):
                if (i1, i2) in dp:
                        continue
                if s1[i1] == s2[i2]:
                    res = max(res, 1 + dfs(i1 + 1, i2 + 1))
                    


        return res
        
        
        

