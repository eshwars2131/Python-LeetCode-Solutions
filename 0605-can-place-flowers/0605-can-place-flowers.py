class Solution:
    def canPlaceFlowers(self, flowerbed, n):
        a = [0] + flowerbed + [0]
        for i in range(1, len(a) - 1):
            if not (a[i - 1] or a[i] or a[i + 1]):
                a[i] = 1
                n -= 1
        return n <= 0
