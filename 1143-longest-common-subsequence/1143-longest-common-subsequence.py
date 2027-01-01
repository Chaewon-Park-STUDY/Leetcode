# 풀이1) 2차원 DP
# dp[i][j] = text1의 앞 i글자와 text2의 앞 j글자의 LCS 길이 (0번 행, 0번 열은 빈 문자열이라 0)
# 마지막 글자 text1[i - 1], text2[j - 1]이
#   같으면: 두 글자를 한 쌍으로 쓰고 양쪽 다 한 글자 뺀 대각선 + 1
#   다르면: 둘 중 하나는 못 쓰니까 왼쪽(text2에서 한 글자 뺌), 위(text1에서 한 글자 뺌) 중 큰 값
# Time: O(m * n), Space: O(m * n)
class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        m, n = len(text1), len(text2)
        dp = [[0 for _ in range(n + 1)] for _ in range(m + 1)]
        for i in range(1, m + 1):
            for j in range(1, n + 1):
                if text1[i - 1] == text2[j - 1]:
                    dp[i][j] = dp[i - 1][j - 1] + 1
                else:
                    dp[i][j] = max(dp[i][j - 1], dp[i - 1][j])
        return dp[m][n]