# 2097. Valid Arrangement of Pairs

from collections import defaultdict

class Solution:
    def validArrangement(self, pairs):
        # Part 1: Create graph and degree dictionaries
        graph = defaultdict(list)
        indegree = defaultdict(int)
        outdegree = defaultdict(int)

        # Part 2: Build graph and calculate degrees
        for start, end in pairs:
            graph[start].append(end)

            outdegree[start] += 1
            indegree[end] += 1

        # Part 3: Find starting node
        start_node = pairs[0][0]

        for node in outdegree:
            if outdegree[node] - indegree[node] == 1:
                start_node = node
                break

        # Part 4: Hierholzer's algorithm
        stack = [start_node]
        result = []

        while stack:
            current = stack[-1]

            if graph[current]:
                next_node = graph[current].pop()
                stack.append(next_node)

            else:
                result.append(stack.pop())

        # Part 5: Reverse the result
        result.reverse()

        # Part 6: Convert nodes into pairs
        ans = []

        for i in range(len(result)-1):
            ans.append([result[i], result[i+1]])

        return ans


solution = Solution()
pairs = [[5, 1], [4, 5], [11, 9], [9, 4]]
print(solution.validArrangement(pairs))



