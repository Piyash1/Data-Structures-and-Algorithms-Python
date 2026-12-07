# 2086. Minimum Number of Food Buckets to Feed the Hamsters

class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        hamsters = list(hamsters)
        buckets = 0
        n = len(hamsters)

        for i in range(n):

            if hamsters[i] != 'H':
                continue

            # Already fed by the left bucket
            if i > 0 and hamsters[i - 1] == 'B':
                continue

            # Prefer placing bucket on the right
            if i + 1 < n and hamsters[i + 1] == '.':
                hamsters[i + 1] = 'B'
                buckets += 1

            # Otherwise place bucket on the left
            elif i > 0 and hamsters[i - 1] == '.':
                hamsters[i - 1] = 'B'
                buckets += 1

            else:
                return -1

        return buckets


solution = Solution()
hamsters = "H..H"
print(solution.minimumBuckets(hamsters))
