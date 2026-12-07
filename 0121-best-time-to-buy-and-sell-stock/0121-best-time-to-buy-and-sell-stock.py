class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        #문제 풀이 핵심 아이디어
        # dp로 접근하되 dp의 각 칸은 파는 시점을 의미
        # 전역 변수로 profit을 하나 설정하고 max로 갱신, 만약 최종 profit이 음수이면 0 반환
        # 최저가는 어떻게 저장할까? (복잡도를 최소한으로 하면서) --> 관건
        # 0,0, 4, 2, 5, 3
        m=len(prices)
        dp= prices.copy()
        dp[0]=0
        min_val=prices[0]
        for i in range(1,m):
            min_val=min(min_val,dp[i])
            dp[i]-=min_val
        if max(dp)>0:
            return max(dp)
        return 0

