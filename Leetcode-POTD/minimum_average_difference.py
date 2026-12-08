# 2256. Minimum Average Difference

class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)

        leftSum = 0
        rightSum = sum(nums)

        minDiff = float('inf')
        answer = 0

        for i in range(n):

            # Move current element from right to left
            leftSum += nums[i]
            rightSum -= nums[i]

            # Calculate left average
            leftAvg = leftSum // (i + 1)

            # Calculate right average
            if i == n - 1:
                rightAvg = 0
            else:
                rightAvg = rightSum // (n - i - 1)

            # Calculate absolute difference
            diff = abs(leftAvg - rightAvg)

            # Update minimum difference
            if diff < minDiff:
                minDiff = diff
                answer = i

        return answer


solution = Solution()
nums = [2, 5, 3, 9, 5, 3]
print(solution.minimumAverageDifference(nums))
