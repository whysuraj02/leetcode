# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def numComponents(self, head: ListNode | None, nums: list[int]) -> int:
        myset = set(nums)
        comp = 0
        curr = head
        st = set()
        while curr:
            if curr.val in myset:
                st.add(curr.val)
            else:
                if len(st) > 0:
                    comp += 1
                    st.clear()
            curr = curr.next
        
        if len(st) > 0:
            comp += 1
            
        return comp
