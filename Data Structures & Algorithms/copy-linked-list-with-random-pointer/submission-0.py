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
        if head is None:
            return None
        
        original_to_copy = {}
        newHead = Node(head.val)

        original_to_copy[head] = newHead

        original = head.next
        while original:
            original_to_copy[original] = Node(original.val)
            original = original.next
        
        original = head
        while original:
            copy = original_to_copy[original]

            copy.next = original_to_copy.get(original.next)
            copy.random = original_to_copy.get(original.random)

            original = original.next
        
        return newHead

