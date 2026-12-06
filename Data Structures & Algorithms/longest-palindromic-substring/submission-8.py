class Solution:
    def longestPalindrome(self, s: str) -> str:

        result = "" 
        dp ={}
        n = len(s)
                
        for l in range (n-1,-1,-1):
            for r in range (l,len(s)):
                if s[l] == s[r] and ( r-l <=2 or dp.get(((l+1),(r-1)), False )):
                    dp[(l,r) ]=  True 
                    if r-l+1 > len(result) : 
                        result = s[l:r+1]
        
        return result 
        