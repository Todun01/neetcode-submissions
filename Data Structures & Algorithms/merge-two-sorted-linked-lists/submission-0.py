# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode(0, None)
        a= list1
        b = list2
        p = dummy
        while a or b:
            if not a :
                p.next = b
                b = b.next
            elif not b:
                p.next = a
                a = a.next
            elif a.val >= b.val:
                p.next = b
                b = b.next
            elif a.val < b.val:
                p.next = a
                a = a.next
            p = p.next
        return dummy.next
            