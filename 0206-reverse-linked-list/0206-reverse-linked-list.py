# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
# 풀이1) 재귀 - 끝까지 내려갔다가 돌아오면서 화살표 방향을 뒤집음
# 마지막 노드가 새 head라 그대로 위로 넘겨 받기만 함
# Time: O(n), Space: O(n) - 재귀 호출 스택
class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        def dfs(node):
            if not node or not node.next:   # 빈 리스트거나 마지막 노드
                return node
            new_head = dfs(node.next)
            node.next.next = node           # 다음 노드가 나를 가리키게
            node.next = None                # 순서 바꾸면 node.next가 None이 돼서 위 줄에서 에러
            return new_head
        return dfs(head)