# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def isPalindrome(self, head: ListNode | None) -> bool:
        mystack = []
        n = 0
        curr = head
        while curr is not None:
            n += 1
            mystack.append(curr.val)
            curr = curr.next
        curr = head
        for _ in range((n//2)+1 ):
            p_val = mystack.pop()
            if curr.val != p_val:
                return False
            curr = curr.next
        return True
        