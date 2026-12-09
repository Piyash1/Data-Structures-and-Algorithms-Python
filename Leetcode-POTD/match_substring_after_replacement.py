# 2301. Match Substring After Replacement

class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        # Step 1: Build the mapping dictionary
        hashmap = {}

        for mapping in mappings:
            char_from = mapping[0]
            char_to = mapping[1]

            if char_from not in hashmap:
                hashmap[char_from] = set()

            hashmap[char_from].add(char_to)

        # Step 2: Check every possible substring

        m = len(s)
        n = len(sub)

        for i in range(m-n+1):
            found = True

            # Step 3: Compare characters
            for j in range(n):
                c1 = sub[j]
                c2 = s[i+j]

                # Check whether replacement is possible
                if c1 != c2 and c2 not in hashmap.get(c1, set()):
                    found = False
                    break

            # If every character matches
            if found:
                return True

        return False




solution = Solution()
s = "fool3e7bar"
sub = "leet"
mappings = [["e", "3"], ["t", "7"], ["t", "8"]]
print(solution.matchReplacement(s, sub, mappings))
