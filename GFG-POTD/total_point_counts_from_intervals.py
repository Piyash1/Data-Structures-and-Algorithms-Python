# Total Point Counts from Intervals

class Solution:
    def pointCounts(self, n: int, intervals: list[list[int]]) -> list[int]:
        # process every intervals
        diff = [0] * n

        for l, r, count in intervals:
            diff[l] += count

            if r + 1 < n:
                diff[r+1] -= count

        # calculate prefix sum
        result = [0] * n

        running_sum = 0

        for i in range(n):
            running_sum += diff[i]
            result[i] = running_sum

        return result


solution = Solution()
n = 5
intervals = [[0, 1, 9], [1, 3, 5], [2, 4, 7]]
print(solution.pointCounts(n, intervals))
