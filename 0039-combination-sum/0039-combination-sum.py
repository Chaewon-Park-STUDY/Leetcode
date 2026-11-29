

class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        m = len(candidates)
        dp = [[[] for _ in range(target + 1)] for _ in range(m + 1)]
        for i in range(m + 1):
            dp[i][0] = [[]]  # 합 0: 아무것도 안 고른 조합 1개
        for i in range(1, m + 1):
            c = candidates[i - 1]  # i행에서 새로 추가되는 숫자
            for t in range(target + 1):
                dp[i][t] = dp[i-1][t][:]  # c를 안 쓴 조합 (복사)
                if t >= c:
                    for comb in dp[i][t - c]:
                        dp[i][t].append(comb + [c])  # c를 하나 더 쓴 조합
        return dp[m][target]