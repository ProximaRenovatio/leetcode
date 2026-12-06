
from collections import defaultdict, Counter

class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
            graph = defaultdict(list)
                    degree = Counter()

                            # Build the directed graph and calculate degree differences.
                                    for u, v in pairs:
                                                graph[u].append(v)
                                                            degree[u] += 1
                                                                        degree[v] -= 1

                                                                                # Find the starting node.
                                                                                        start = pairs[0][0]

                                                                                                for node, diff in degree.items():
                                                                                                            if diff == 1:
                                                                                                                            start = node
                                                                                                                                            break

                                                                                                                                                    # Hierholzer's algorithm (iterative).
                                                                                                                                                            stack = [start]
                                                                                                                                                                    path = []

                                                                                                                                                                            while stack:
                                                                                                                                                                                        node = stack[-1]

                                                                                                                                                                                                    if graph[node]:
                                                                                                                                                                                                                    neighbor = graph[node].pop()
                                                                                                                                                                                                                                    stack.append(neighbor)
                                                                                                                                                                                                                                                else:
                                                                                                                                                                                                                                                                path.append(stack.pop())

                                                                                                                                                                                                                                                                        # Reconstruct the edges in reverse order.
                                                                                                                                                                                                                                                                                path.reverse()

                                                                                                                                                                                                                                                                                        return [
                                                                                                                                                                                                                                                                                                    [path[i], path[i + 1]]
                                                                                                                                                                                                                                                                                                                for i in range(len(path) - 1)
                                                                                                                                                                                                                                                                                                                        ]
                                                                                                                                                                                                                                                                                                                        