class Solution:
    def coinChange(self, coins: list[int], amount: int) -> int:
        dp=[10**10 for _ in range(amount+1)]
        dp[0]=0
        for i in range(1, amount + 1):   
            for elem in coins:
                if elem<=i:
                    dp[i]=min(dp[i],dp[i-elem]+1)
        if dp[-1]==10**10:
            return -1
        else:
            return dp[-1]