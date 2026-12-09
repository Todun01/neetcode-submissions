# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        dummy = ListNode(0, head)
        node = dummy
        nodes = []

        while node.next:
            if node in nodes:
                return True
            nodes.append(node)
            node = node.next
        return False