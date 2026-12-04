# Question
# LeetCode 977 - Squares of a Sorted Array



# Solution
class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        low = 0
        high = len(nums) - 1

        result = [0] * len(nums)

        for i in range(len(nums)-1,-1,-1):
            if abs(nums[low]) > abs(nums[high]):
                result[i] = nums[low] ** 2
                low += 1
            else:
                result[i] = nums[high] ** 2
                high -= 1

        return result 
        