class Solution:
    def rotate(self, nums, k):
        k = k % len(nums)
        if k:
            nums[:] = nums[-k:] + nums[:-k]