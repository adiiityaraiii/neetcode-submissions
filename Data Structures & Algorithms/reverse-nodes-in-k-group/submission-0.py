# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        cnt = 0
        temp = head

        while cnt < k:
            if temp is None:
                return head
            
            temp = temp.next
            cnt += 1
        
        prevNode = self.reverseKGroup(temp, k)

        cnt = 0
        temp = head

        while cnt < k:
            tempNext = temp.next
            temp.next = prevNode
            prevNode = temp
            temp = tempNext

            cnt += 1
        
        return prevNode




