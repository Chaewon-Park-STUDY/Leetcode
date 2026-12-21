# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next





#풀이2: 복잡도는 올라가지만 간단
class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        store=[]
        node=head
        while node:                # 순차적으로 모으기
            store.append(node.val)
            node=node.next

        node=head                   # 처음 노드로 다시
        while node:                 # 뒤에서부터
            node.val=store.pop()
            node=node.next
        return head



# 풀이1) 재귀 - 끝까지 내려갔다가 돌아오면서 화살표 방향을 뒤집음 (ex1: 4로 돌아왔을 때 5.next = 4)
# 노드가 최대 5000개라 recursive depth exceedeed에 걸릴 수 있어서 반복문 풀이도 고민
# Time: O(n), Space: O(n) - 재귀 호출 스택
# class Solution:
#     def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
#         def dfs(node):
#             if not node or not node.next:   # 빈 리스트거나 마지막 노드
#                 return node
#             new_head = dfs(node.next)
#             node.next.next = node           # 다음 노드가 나를 가리키게
#             node.next = None                # 순서 바꾸면 node.next가 None이 돼서 위 줄에서 에러
#             return new_head
#         return dfs(head)