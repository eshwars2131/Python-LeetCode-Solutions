class Solution:
    def sortList(self, head):
        values = []
        current = head
        while current:
            values.append(current.val)
            current = current.next
        values.sort()
        current = head
        for v in values:
            current.val = v
            current = current.next
        return head
