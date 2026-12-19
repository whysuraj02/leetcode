# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def rotateRight(self, head: ListNode | None, k: int) -> ListNode | None:
        if head is None or head.next is None:
            return head

        n = 0
        remain = 0

        curr = head
        while curr is not None:
            n += 1
            curr = curr.next

        if k % n == 0:
            return head
        else:
            remain = k % n
        
        count = 0
        while count < remain:
            temp = head
            curr = temp
            prev = None
            while curr.next is not None:
                prev = curr
                curr = curr.next
            prev.next = None
            curr.next = head
            head = curr                                                         
            count += 1
        return curr
        
            


