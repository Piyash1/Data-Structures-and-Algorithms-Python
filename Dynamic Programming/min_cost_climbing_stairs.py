# 746. Min Cost Climbing Stairs

class Solution:
    def minCostClimbingStairs(self, cost: list[int]) -> int:
        n = len(cost)

        # minimum cost for next two position
        next1 = 0
        next2 = 0

        # move from right to left
        for i in range(n-1, -1, -1):
            #calculate the current minimum cost
            current = cost[i] + min(next1, next2)

            # shift the vairbales
            next2 = next1
            next1 = current
        
        return min(next1, next2)


# Example usage
if __name__ == "__main__":
    solutin = Solution()
    cost = [10,15,20]
    print(solutin.minCostClimbingStairs(cost))


# recursion solution

# def solution(cost):
#     def solve(i):
#         if i >= len(cost):
#             return 0

#         one_step = solve(i+1)

#         two_step = solve(i+2)

#         return cost[i] + min(one_step, two_step)

#     return min(solve(0), solve(1))


# cost = [10,15,20]
# print(solution(cost))


# memorization approach

# def solution(cost):
#     n = len(cost)

#     dp = [-1] * n

#     def solve(i):
#         if i >= len(cost):
#             return 0
        
#         if dp[i] != -1:
#             return dp[i]

#         one_step = solve(i+1)

#         two_step = solve(i+2)

#         dp[i] =  cost[i] + min(one_step, two_step)
        
#         return dp[i]

#     return min(solve(0), solve(1))


# tabulation 

# def solution(cost):
#     n = len(cost)

#     dp = [0] * (n+2)

#     for i in range(n-1, -1, -1):
#         dp[i] = cost[i] + min(dp[i+1], dp[i+2])
    
#     return min(dp[0], dp[1])
