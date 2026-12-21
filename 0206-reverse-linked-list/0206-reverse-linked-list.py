# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

# 풀이3) 반복 - 앞에서부터 걸어가면서 화살표를 바로 앞 노드 쪽으로 하나씩 돌림
# 화살표를 돌리면 다음 노드로 가는 길이 끊겨서 nxt에 미리 기억
# 끝나면 node는 None, front가 마지막으로 돌린 노드 = 새 head
# Time: O(n), Space: O(1)
class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        front = None                # 1번 노드는 꼬리가 되니 앞 노드는 None
        node = head
        while node:
            nxt = node.next
            node.next = front
            front = node
            node = nxt
        return front


# 풀이2) 리스트 - 값을 리스트에 모았다가 뒤에서부터 꺼내 기존 노드 val을 덮어씀
# 노드 연결은 그대로 두고 값만 바꿈
# Time: O(n), Space: O(n) - store
# class Solution:
#     def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
#         store=[]
#         node=head
#         while node:
#             store.append(node.val)
#             node=node.next
#         node=head
#         while node:
#             node.val=store.pop()
#             node=node.next
#         return head


# 풀이1) 재귀 - 끝까지 내려갔다가 돌아오면서 화살표 방향을 뒤집음 (ex1: 4로 돌아왔을 때 5.next = 4)
# 노드가 최대 5000개라 Python 기본 재귀 한도(1000)에 걸릴 수 있어서 반복문 풀이도 고민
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