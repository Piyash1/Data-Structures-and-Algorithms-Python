# 3545. Minimum Deletions for At Most K Distinct Characters

class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq = {}

        for ch in s:
            freq[ch] = freq.get(ch, 0) + 1

        frequencies = list(freq.values())
        frequencies.sort()

        extra = len(frequencies) - k

        deletion = 0

        for i in range(extra):
            deletion += frequencies[i]

        return deletion


solution = Solution()
s = "abc"
k = 2
print(solution.minDeletion(s, k))
