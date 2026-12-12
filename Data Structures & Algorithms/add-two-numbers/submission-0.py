# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        dL1 = []
        dL2 = []
        p1 = l1
        p2 = l2

        while p1:
            dL1.append(str(p1.val))
            p1 = p1.next
        while p2:
            dL2.append(str(p2.val))
            p2 = p2.next
        res = int("".join(reversed(dL1))) + int("".join(reversed(dL2)))
        resString = str(res)
        resList = ListNode(0)
        r = resList
        for c in reversed(resString):
            r.next = ListNode(int(c))
            r = r.next
        return resList.next