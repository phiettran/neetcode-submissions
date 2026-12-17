# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        left = head 
        right = head
        length = 0 # length of list
        while right:
            right = right.next
            length += 1
        if length == n:
            return head.next
        start = 0
        while start < (length - n - 1): # iterate until finding nth node from end
            left = left.next
            start += 1
        
        left.next = left.next.next
        return head
    