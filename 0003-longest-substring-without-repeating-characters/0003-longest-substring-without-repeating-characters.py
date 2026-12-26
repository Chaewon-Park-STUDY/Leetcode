class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        m=len(s)
        visited=set()
        dp=[1 for _ in range(m)]
        visited.add(s[0])
        for i in range(1,m):
            if s[i] not in visited:
                visited.add(s[i])
                dp[i]=dp[i-1]+1
            else:
                visited=set()
                visited.add(s[i])
        return max(dp)