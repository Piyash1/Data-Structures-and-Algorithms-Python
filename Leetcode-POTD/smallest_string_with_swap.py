# 1202. Smallest String With Swaps

from collections import deque

class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)

        # Step 1: Build the graph
        graph = [[] for _ in range(n)]

        for a, b in pairs:
            graph[a].append(b)
            graph[b].append(a)

        # Step 2: Track visited nodes
        visited = set()

        # Step 3: Create the result list
        result = list(s)

        # Step 4: Find connected components using BFS
        for i in range(n):

            if i not in visited:

                queue = deque([i])

                component = []

                visited.add(i)

                while queue:

                    node = queue.popleft()

                    component.append(node)

                    for neighbor in graph[node]:

                        if neighbor not in visited:

                            visited.add(neighbor)

                            queue.append(neighbor)

                # Step 5: Sort component indices
                component.sort()

                # Step 6: Collect and sort characters
                chars = []

                for index in component:
                    chars.append(s[index])

                chars.sort()

                # Step 7: Put sorted characters back
                for j in range(len(component)):
                    result[component[j]] = chars[j]

        return "".join(result)


# Example usage
if __name__ == "__main__":
    solution = Solution()
    s = "dcab"
    pairs = [[0, 3], [1, 2]]
    print(solution.smallestStringWithSwaps(s, pairs))




#def solution(s, pairs)
#     n = len(s)

#     # step 1: build the graph
#     graph = [[] for _ in range(n)]

#     for a, b in pairs:
#         graph[a].append(b)
#         graph[b].append(a)

#     # step 2: track visited nodes
#     visited = set()

#     # step 3: dfs to collect the connected components
#     def dfs(node, component):
#         visited.add(node)

#         component.append(node)

#         for neighbour in graph[node]:
#             if neighbour not in visited:
#                 dfs(neighbour, component)

#     # step 4: create result
#     result = list(s)

#     # step 5: Find and process every component
#     for i in range(n):
#         if i not in v

