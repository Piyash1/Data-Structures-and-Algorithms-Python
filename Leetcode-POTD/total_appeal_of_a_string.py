# 2262. Total Appeal of A String

class Solution:
    def appealSum(self, s: str) -> int:
        n = len(s)
        last_seen = {}
        result = 0

        for i in range(n):
            ch = s[i]
            
            prev = last_seen.get(ch, -1)

            contribution = (i-prev) * (n-i)

            result += contribution

            last_seen[ch] = i

        return result


solution = Solution()
s = "abbca"
print(solution.appealSum(s))
