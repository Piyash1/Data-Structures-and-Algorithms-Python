# Largest Permutation with Corner Insertions

from collections import deque

class Solution:
    def largestPermutation(self, arr: list[int]) -> list[int]:
        result = deque()

        for num in arr:

            # First element
            if len(result) == 0:
                result.append(num)

            # Greater than OR equal to first element
            elif num >= result[0]:
                result.appendleft(num)

            # Otherwise insert at the end
            else:
                result.append(num)

        return list(result)



solution = Solution()
arr = [2, 5, 1, 7, 3]
print(solution.largestPermutation(arr))
