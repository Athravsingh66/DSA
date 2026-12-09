# Question
# LeetCode 189 - Rotate Array



# Solution
class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        if not nums:
            return 
            
        k = k % len(nums)
        result = nums[-k:] + nums[:-k]

        nums[:] = result
        