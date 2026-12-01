# 1201. Ugly Number III

from math import gcd

class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        # calculate LCM of two numbers
        def lcm(x, y):
            return (x*y) // gcd(x,y)

        ab = lcm(a, b)
        ac = lcm(a, c)
        bc = lcm(b, c)

        # calculate LCM of all three numbers
        abc = lcm(ab, c)

        # count ugly numbers from 1 to x
        def count_ugly(x):
            return (
                x // a
                + x // b
                + x // c
                - x // ab
                - x // ac
                - x // bc
                + x // abc
            )
        
        # binary search
        left = 1
        right = 2 * 10**9

        while left < right:
            mid = (left + right) // 2
            
            if count_ugly(mid) >= n:
                right = mid
            
            else:
                left = mid + 1

        return left


# Example usage
if __name__ == "__main__":
    solution = Solution()
    n = 3
    a = 2
    b = 3
    c = 5
    print(solution.nthUglyNumber(n, a, b, c))
