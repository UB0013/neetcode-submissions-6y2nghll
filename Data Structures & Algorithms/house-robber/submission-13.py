class Solution:
    def rob(self, nums: List[int]) -> int:
        dp = {}
        def dfs (nums,i): 
            if nums ==[]:
                return 0 
            if i >= len (nums):
                return 0 
            if i in dp :
                return dp[i]
            dp [i] = max (nums[i] + dfs(nums,i+2), dfs(nums,i+1))
            return dp[i]
        return dfs(nums,0)
    

        