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
        copies = {None : None}
        p = head
        while p:
            copies[p] = Node(p.val, None, None)
            p = p.next
        
        p = head
        while p:
            copy = copies[p]
            copy.next = copies[p.next]
            copy.random = copies[p.random]
            p = p.next
        
        return copies[head]
        
        