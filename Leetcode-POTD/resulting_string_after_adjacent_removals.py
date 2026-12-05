# 3561. Resulting String After Adjacent Removals

class Solution:
    def resultingString(self, s: str) -> str:
        stack = []

        for c in s:
            if stack and abs(ord(c) - ord(stack[-1])) in (1, 25):
                stack.pop()
            else:
                stack.append(c)

        return "".join(stack)


if __name__ == "__main__":
    solution = Solution()
    s = "abc"
    result = solution.resultingString(s)
    print(result)  # Output: c