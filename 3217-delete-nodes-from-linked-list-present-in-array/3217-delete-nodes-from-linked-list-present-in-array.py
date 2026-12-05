# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def modifiedList(self, nums: List[int], head: Optional[ListNode]) -> Optional[ListNode]:
        my_set = set(nums)
        curr = head
        prev = None
        while curr is not None:
            if curr.val in my_set and prev is None:
                head = curr.next
                curr = curr.next
            elif curr.val in my_set and prev is not None:
                prev.next = curr.next
                curr = curr.next
            else:
                prev = curr
                curr = curr.next
        return head