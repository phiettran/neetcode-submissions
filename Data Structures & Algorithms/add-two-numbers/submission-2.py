# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode() # create a dummy node and remember the start
        tail = dummy # tail so we can add to the dummy node
        carryover = 0 # carryover
        while l1 or l2 or carryover >= 1: # while we can look through either list 
            add = (
                l1.val if l1 else 0 # if l1 still exists, add
                ) + (
                    l2.val if l2 else 0 # if l2 still exists, add

                    ) + carryover # carry over comes from previous addition
            tail.next = ListNode(add % 10) # get the digit for the next
            tail = tail.next # iterate tail
            carryover = 1 if (add // 10) >= 1 else 0 # if there is carry over, add it for the next loop
            l1 = l1.next if l1 else None # iterate if exists
            l2 = l2.next if l2 else None # iterate if exists
                
        return dummy.next
        # return the dummy which we remembered from the start
