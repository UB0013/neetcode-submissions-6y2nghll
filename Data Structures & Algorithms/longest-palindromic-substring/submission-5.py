class Solution:
    def longestPalindrome(self, s: str) -> str:
        dp = { }
        def dfs (s,l,r):
            if s == "":
                return ""
            if l > r : 
                return ""
            if l == r : 
                return s[l:r+1]
            if (l,r) in dp :
                return dp[l,r]
            
            
            inner = dfs(s, l+1, r-1)

            if s[l] == s[r] and len(inner) == r-l-1:
                dp[l,r] = s[l:r+1]

                return dp[l,r]

            
            left = dfs (s,l, r-1)
            right =  dfs (s,l+1, r)
            dp[l,r] = left  if len (left) >= len(right) else right
            return  dp[l,r]

        return dfs(s, 0, len(s)-1)
            


            
            

        