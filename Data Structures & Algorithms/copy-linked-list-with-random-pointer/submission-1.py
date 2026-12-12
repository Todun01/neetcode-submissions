"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        if not head:
            return head
        copies = {}
        p = head
        while p:
            copies[p] = Node(p.val, None, None)
            p = p.next
        
        for node, copy in copies.items():
            if node.next:
                copy.next = copies[node.next]
            else:
                copy.next = None
            if node.random:
                copy.random = copies[node.random]
            else:
                copy.random = None
        return copies[head]
        
        