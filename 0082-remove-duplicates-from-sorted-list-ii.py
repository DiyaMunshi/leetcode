# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def deleteDuplicates(self, head):
        d = ListNode(0)
        d.next = head
        p = d
        c = head

        while c:
            if c.next and c.val == c.next.val:
                v = c.val
                while c and c.val == v:
                    c = c.next
                p.next = c
            else:
                p = c
                c = c.next

        return d.next