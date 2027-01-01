class Solution:
    def lastStoneWeight(self, stones):
        while len(stones) > 1:
            stones.sort()
            a = stones.pop()
            b = stones.pop()
            if a != b:
                stones.append(a - b)
        if stones:
            return stones[0]
        return 0
