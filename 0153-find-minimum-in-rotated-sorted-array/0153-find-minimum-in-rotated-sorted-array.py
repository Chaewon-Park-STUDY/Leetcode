
#2번째 풀이:투인터 방식 
#right는 고정하고 왼쪽만 이동
class Solution:
    def findMin(self, nums: list[int]) -> int:
        left,right=0,-1
        while nums[left]>nums[right]: #처음으로 오름차순이 되기 전까지
            left+=1
        return nums[left]



 
# 풀이1) 정렬 후 원래 배열이 될 때까지 rotate
# Time: O(n^2) - 정렬 O(n log n) + 최대 n번 회전, 문제조건에 위배되기에 다시  'You must write an algorithm that runs in O(log n) time.'
# Space: O(n) 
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

        