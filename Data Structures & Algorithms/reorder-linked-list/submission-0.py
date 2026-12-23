# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # [0, n-1, 1, n-2, 2, n-3, ...]
        # O(n) time and O(1) extra space,
        # find the middle
        slow, fast = head, head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        # reverse the second half
        prev = None
        cur = slow.next
        slow.next = None
        while cur:
            temp = cur.next
            cur.next = prev
            prev = cur
            cur = temp
        
        # merge the two halves together
        dummy = ListNode()
        tail = dummy
        list_1, list_2 = head, prev
        while list_1 and list_2:
            temp1, temp2 = list_1.next, list_2.next
            
            tail.next = list_1
            list_1.next = list_2
            tail = list_2

            list_1 = temp1
            list_2 = temp2
        tail.next = list_1