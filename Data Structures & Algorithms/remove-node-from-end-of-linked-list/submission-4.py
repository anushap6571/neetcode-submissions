# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:

        # case 1: remove the first element
        # if n == 1:
        #     head = head.next
        #     return head

        # count number of nodes 
        cur = head
        if head != None:
            count = 1
            while cur and cur.next:
                cur = cur.next
                count += 1
        print(count)
        remove = count - n 
        if remove == 0:
            return head.next # delete the head 
        cur = head
        for i in range (0, count - n - 1):
            cur = cur.next
        
        print(cur.val)
        cur.next = cur.next.next
        return head




        