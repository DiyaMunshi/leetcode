# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def rotateRight(self, head, k):
        if not head or not head.next or k == 0:
            return head

        n = 1
        t = head
        while t.next:
            t = t.next
            n += 1

        k = k % n
        if k == 0:
            return head

        t.next = head
        s = n - k - 1
        p = head
        for _ in range(s):
            p = p.next

        r = p.next
        p.next = None
        return r