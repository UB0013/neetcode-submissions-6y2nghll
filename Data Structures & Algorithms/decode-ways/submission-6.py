class Solution:
    def numDecodings(self, s: str) -> int:
        ways = 0 
        n = len (s)
        dp = { }
        


        def dfs (i) :
            if i == len(s) :
                return 1
            if s[i] == "0" :
                return 0 
            if i in dp :
                return dp[i]
            ways = dfs(i+1) 
            
            if i+1< n : 
                num = int (s[i:i+2])
                if 10<= num <= 26:

                    ways += dfs(i+2) 
            dp[i] = ways 

            return ways

        return dfs(0)

        