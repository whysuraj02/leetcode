# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reorderList(self, head: ListNode | None) -> None:
        """
        Do not return anything, modify head in-place instead.
        """
        slow = head
        fast = head
        while fast and fast.next:
            slow = slow.next
            fast  = fast.next.next
        
        temp = slow.next
        slow.next =  None
        prev = None
        while temp is not None:
            front = temp.next
            temp.next = prev
            prev = temp
            temp = front

        curr = head
        while prev :
            front = curr.next
            tail = prev.next
            curr.next = prev
            prev.next = front
            curr =  front
            prev = tail
            

        


        


        