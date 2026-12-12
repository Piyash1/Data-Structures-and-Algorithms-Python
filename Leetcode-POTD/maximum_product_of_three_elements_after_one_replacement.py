
# 3732. Maximum Product of Three Elements After One Replacement

from typing import List

class Solution:
    def maxProduct(self, nums: List[int]) -> int:

        # Store the two largest absolute values
        largest = 0
        second_largest = 0

        # Traverse the array only once
        for num in nums:

            # Convert negative numbers into positive values
            value = abs(num)

            # Found a new largest value
            if value > largest:
                second_largest = largest
                largest = value

            # Found a new second-largest value
            elif value > second_largest:
                second_largest = value

        # Maximum possible product
        return largest * second_largest * 100000


if __name__ == "__main__":
    sol = Solution()

    nums = [-4, -2, -1, -3]

    print(sol.maxProduct(nums))  # 1200000

