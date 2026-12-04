# 3884. First Matching Character From Both Ends

class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        left = 0
        right = len(s) - 1

        while left <= right:
            if s[left] == s[right]:
                return left

            left += 1
            right -= 1

        return -1


# Exmaple usage
if __name__ == "__main__":
    solution = Solution()
    s = "abcacbd"
    print(solution.firstMatchingIndex(s))
