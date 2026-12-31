class Solution:
    def isHappy(self, n):
        seen = set()
        while n != 1:
            if n in seen:
                return False
            seen.add(n)
            total = 0
            for d in str(n):
                total += int(d) * int(d)
            n = total
        return True
