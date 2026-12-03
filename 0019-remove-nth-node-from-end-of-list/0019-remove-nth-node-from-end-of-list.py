# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def __init__(self):
        self.head = None
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        nlen = 0
        curr = head
        while curr:
            nlen += 1
            curr = curr.next
        
        pos = nlen - n
        if pos == 0:
            head = head.next
            return head
        count = 0
        current = head
        prev = None
        while current is not None and count < pos:
            prev = current
            current = current.next
            count += 1
        prev.next = current.next
        current = prev.next

        return head

        
        