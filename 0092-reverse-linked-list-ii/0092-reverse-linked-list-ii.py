# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head: ListNode | None, left: int, right: int) -> ListNode | None:
        if head is None or head.next is None:
            return head

        if left == right:
            return head

        count = 1
        prev = None
        temp = head
        p = None
        l = None
        while count <= right and temp is not None:
            if count == left:
                l = temp
                while count <= right and temp is not None:
                    front = temp.next
                    temp.next = prev
                    prev = temp
                    temp = front
                    count += 1
            else:
                p = temp
                temp = temp.next
                count += 1

        if p is None:
            head = prev
        else:
            p.next = prev
        
        l.next = temp

        return head

        # temp = head
        # stack = []
        # count = 1
        # while temp:
        #     if count >= left and count <= right:
        #         stack.append(temp.val)
        #     count += 1
        #     temp = temp.next
        
        # curr = head
        # count = 1
        # while curr :
        #     if count >= left and count <= right:
        #         e = stack.pop()
        #         curr.val = e
        #     count += 1
        #     curr = curr.next
        # return head

