# Question
# LeetCode 496 - Next Greater Element I




# Solution
class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        ans = []
        for num in nums1:
            pos = nums2.index(num)
            next_greater = -1
            
            for j in range(pos + 1 , len(nums2)):
                if nums2[j] > num:
                    next_greater = nums2[j]
                    break
            ans.append(next_greater)

        return ans
        