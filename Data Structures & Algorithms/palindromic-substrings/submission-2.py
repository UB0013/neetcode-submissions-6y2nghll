class Solution:
    def countSubstrings(self, s: str) -> int:
        n = len (s)
        count = 0 

        dp = {}

   
        for l in range (n-1,-1,-1):
            for r in range (l,n):
                if  s[l] == s[r] and (r-l <=2 or dp.get((l+1,r-1),False))  :
                    dp[(l,r)] =True 
                    count +=1 
        

        return count 


        