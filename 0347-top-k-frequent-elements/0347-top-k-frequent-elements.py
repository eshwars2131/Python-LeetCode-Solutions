
class Solution:
    def topKFrequent(self, nums, k):
        d = {}

        for num in nums:
            d[num] = d.get(num, 0) + 1

        result = sorted(d, key=d.get, reverse=True)

        return result[:k]
