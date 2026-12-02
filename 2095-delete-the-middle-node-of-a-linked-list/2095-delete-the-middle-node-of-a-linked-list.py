# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def deleteMiddle(self, head: ListNode | None) -> ListNode | None:
        curr = head
        n = 0
        while curr:
            n += 1
            curr = curr.next
        if head.next is None:
            return None

        pos = n // 2
        count = 0
        current = head
        prev = None
        while  current is not None and count < pos:
            prev = current
            current = current.next
            count += 1
        prev.next=current.next
        current = prev.next

        return head