# 2295. Replace Elements in an Array

class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        # Step 1: Store each number's index
        position = {}

        for i in range(len(nums)):
            position[nums[i]] = i

        # Step 2: Process every replacement operation
        for old_value, new_value in operations:

            # Find the current index of old_value
            idx = position[old_value]

            # Replace the number in nums
            nums[idx] = new_value

            # Store the new number's index
            position[new_value] = idx

        # Step 3: Return the updated array
        return nums


solution = Solution()
nums = [1, 2, 4, 6]
operations = [[1, 3], [4, 7], [6, 1]]
print(solution.arrayChange(nums, operations))

