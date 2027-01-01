class Solution:
    def longestOnes(self, nums, k):
        left = 0
        for x in nums:
            k -= x == 0
            if k < 0:
                k += nums[left] == 0
                left += 1
        return len(nums) - left
