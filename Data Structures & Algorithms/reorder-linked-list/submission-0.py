# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        dummy = ListNode(0, head)
        p = dummy
        nodes = []
        while p.next:
            nodes.append(p.next)
            p = p.next
        count = 1
        l, r = 0, len(nodes)-1
        while l < r:
            nodes[l].next = nodes[r]
            if l + 1 < r:
                nodes[r].next = nodes[l+1]
            l += 1
            r -= 1
        nodes[l].next = None

