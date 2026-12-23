# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        # keep head on both
        # while we are not at the end zip mergeTwoLists
        # if we have a remaining len of lists return 
        head_1, head_2 = list1, list2
        list3 = ListNode()
        tail = list3
        while head_1 and head_2:
            if head_1.val < head_2.val:
                tail.next = head_1
                head_1 = head_1.next
            else:
                tail.next = head_2
                head_2 = head_2.next
            tail = tail.next
        if head_1:
            tail.next = head_1
        elif head_2:
            tail.next = head_2
        return list3.next