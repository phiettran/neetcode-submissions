# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow, fast = head, head.next
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next  # slow is the middle of the list 
        prev = None
        cur = slow.next
        slow.next = None

        while cur:
            temp = cur.next
            cur.next = prev
            prev = cur 
            cur = temp
        
        first = head # beginning 
        second = prev # head of reversed half

        while second:
            temp = first.next # were changing first.next ptr
            temp2 = second.next # were changing second.next ptr
            first.next = second
            second.next = temp

            first = temp # iterate first half
            second = temp2 # iterate reversed half 

