# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def pairSum(self, head: ListNode | None) -> int:
        mystack = []
        n = 0
        temp = head
        while temp:
            n += 1
            mystack.append(temp.val)
            temp = temp.next
        
        ans = 0
        curr = head
        for _ in range((n//2)+1):
            val = mystack.pop()
            if val + curr.val > ans:
                ans = val + curr.val
                curr = curr.next
            else:
                curr = curr.next
        return ans