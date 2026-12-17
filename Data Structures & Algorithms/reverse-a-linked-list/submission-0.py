# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prev = None
        cur = head 

        while cur:
            temp = cur.next # temp equal to the currents next
            cur.next = prev # the currents next is now equal to prev (head)
            prev = cur # previous is = cur 
            cur = temp 
        return prev
            