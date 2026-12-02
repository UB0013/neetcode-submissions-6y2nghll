class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        dp= {}
        def dfs(cost,i):
            if cost == []:
                return 0 
            if i == len(cost) :
                return 0
            if i > len(cost) :
                return 0 
            if i in dp :
                return dp [i]
            dp [i] = min(cost[i]+dfs(cost,i+1), cost[i]+ dfs(cost,i+2))

            return dp[i]
        return min (dfs(cost,0),dfs(cost,1))
            

        