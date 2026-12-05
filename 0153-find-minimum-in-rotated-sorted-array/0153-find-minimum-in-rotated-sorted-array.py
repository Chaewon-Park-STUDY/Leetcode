class Solution:
    def findMin(self, nums: list[int]) -> int:
        start=nums[0]
        nums.sort()
        trial=0
        while nums[0]!=start:
            end=nums.pop()
            nums.insert(0,end)
            trial+=1
            if nums[0]==start and trial!=0:
                break
        return nums[trial]

        