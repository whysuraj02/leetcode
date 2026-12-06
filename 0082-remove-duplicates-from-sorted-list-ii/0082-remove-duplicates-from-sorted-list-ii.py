# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def deleteDuplicates(self, head: ListNode | None) -> ListNode | None:
        if head is None or head.next is None:
            return head
        prev = None
        curr = head
        currnext = head.next
        while currnext is not None:
            if curr.val != currnext.val:
                prev = curr
                curr = currnext
                currnext = currnext.next
            else:
                if prev is None:
                    while currnext is not None and currnext.val == curr.val :
                        currnext = currnext.next
                    if currnext is None:
                        return None
                    head = currnext
                    curr = currnext
                    currnext = currnext.next
                    
                else:
                    while currnext is not None and currnext.val == curr.val:
                        currnext = currnext.next
                    prev.next = currnext
                    if currnext is None:
                        return head
                    curr = currnext
                    currnext = currnext.next
        return head



        



        