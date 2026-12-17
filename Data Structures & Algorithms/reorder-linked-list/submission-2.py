# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:

        # initialize ptrs 
        slow, fast = head, head.next # head.next to make sure slow is beginning of middle not 1 after
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        # reverse the second half of the lsit 
        prev = None 
        cur = slow.next
        slow.next = None
        while cur: 
            temp = cur.next # save for later
            cur.next = prev # currents next is now prev
            prev = cur # 
            cur = temp

        # rearrange the array accordingly
        first = head
        second = prev
        while second:
            temp = first.next
            temp2 = second.next

            first.next = second
            second.next = temp
            
            first = temp
            second = temp2