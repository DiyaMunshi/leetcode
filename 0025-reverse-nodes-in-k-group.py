# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def reverseKGroup(self, head, k):
        d = ListNode(0)
        d.next = head
        p = d

        while True:
            c = p
            i = 0
            while i < k and c.next:
                c = c.next
                i += 1
            if i < k:
                break

            n = c.next
            u = p.next
            v = n
            while u != n:
                w = u.next
                u.next = v
                v = u
                u = w

            t = p.next
            p.next = v
            p = t

        return d.next
        