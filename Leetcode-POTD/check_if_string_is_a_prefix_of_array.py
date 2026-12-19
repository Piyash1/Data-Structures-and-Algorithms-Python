# 1961. Check If String Is a Prefix of Array

from typing import List

class Solution:
    def isPrefixString(self, s: str, words: List[str]) -> bool:

        result = ""

        for word in words:

            result += word

            if result == s:
                return True

            if len(result) > len(s):
                return False

        return False



solution = Solution()
s = "iloveleetcode"
words = ["i", "love", "leetcode", "apples"]
print(solution.isPrefixString(s, words))
