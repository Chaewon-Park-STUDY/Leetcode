class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if not s:
            return 0
        store={}
        store[s[0]]=0
        m=len(s)
        dp=[1 for _ in range(m)]
        for i in range(1,m):
            dp[i]=min(dp[i-1]+1,i-store.get(s[i], -1))
            store[s[i]]=i
        return max(dp)