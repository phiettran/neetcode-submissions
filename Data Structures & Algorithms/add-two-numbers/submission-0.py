# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode()
        tail = dummy 
        carryover = 0
        while l1 or l2 or carryover >= 1:
            add = (l1.val if l1 else 0) + (l2.val if l2 else 0) + carryover
            tail.next = ListNode(add % 10)
            tail = tail.next
            carryover = 1 if (add // 10) >= 1 else 0
            l1 = l1.next if l1 else None
            l2 = l2.next if l2 else None
                
        return dummy.next
