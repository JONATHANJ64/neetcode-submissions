# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # reverse linked list using pointed approach
        prev = None
        cur = head
        while cur:
            temp = cur.next # temp to future
            cur.next = prev # future to prev
            prev = cur # prev to current
            cur = temp # cur to temp
        return prev