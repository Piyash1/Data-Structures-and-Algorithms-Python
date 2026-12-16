# 3738. Longest Non-Decreasing Subarray After Replacing at Most One Element

from typing import List

class Solution:
    def longestSubarray(self, nums: List[int]) -> int:

        n = len(nums)

        # Part 1: Calculate left lengths
        left = [1] * n

        for i in range(1, n):
            if nums[i] >= nums[i - 1]:
                left[i] = left[i - 1] + 1

        # Part 2: Calculate right lengths
        right = [1] * n

        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                right[i] = right[i + 1] + 1

        # Part 3: Find the best answer
        ans = max(left)

        for i in range(n):

            # Option 1: Extend from left
            if i > 0:
                ans = max(ans, left[i - 1] + 1)

            # Option 2: Extend from right
            if i < n - 1:
                ans = max(ans, right[i + 1] + 1)

            # Option 3: Connect left and right
            if i > 0 and i < n - 1:

                if nums[i - 1] <= nums[i + 1]:

                    length = left[i - 1] + 1 + right[i + 1]

                    ans = max(ans, length)

        return ans


solution = Solution()
nums = [1, 2, 3, 1, 2]
print(solution.longestSubarray(nums))
