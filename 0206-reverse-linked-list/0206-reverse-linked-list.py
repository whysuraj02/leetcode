# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        # mystack = []
        # temp = head
        # while temp is not None:
        #     mystack.append(temp.val)
        #     temp = temp.next
        # temp = head
        # while temp is not None:
        #     e = mystack.pop()
        #     temp.val = e
        #     temp = temp.next
        # return head

        prev = None
        temp = head
        while temp is not None:
            front = temp.next
            temp.next = prev
            prev = temp
            temp = front
        return prev