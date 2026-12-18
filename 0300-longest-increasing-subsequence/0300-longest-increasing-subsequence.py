class Solution:
    def lengthOfLIS(self, nums: list[int]) -> int:
        dp=[0 for _ in range(len(nums))]
        dp[0]=1
        for i in range(1,len(nums)):
            max_val=0
            for j in range(i):
                if nums[j]<nums[i]:
                    max_val=max(max_val,dp[j])
            dp[i]=max_val+1
        return max(dp)

        