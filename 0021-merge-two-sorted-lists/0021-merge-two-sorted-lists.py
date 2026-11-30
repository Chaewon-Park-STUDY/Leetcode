# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
        answer=[]
        while list1 and list2:
            if list1.val<=list2.val:
                answer.append(list1.val)
                list1=list1.next
            else:
                answer.append(list2.val)
                list2=list2.next
        while list1:
            answer.append(list1.val)
            list1=list1.next
        while list2:
            answer.append(list2.val)
            list2=list2.next
        head=None
        for elem in answer[::-1]:
            head=ListNode(elem,head)
        return head