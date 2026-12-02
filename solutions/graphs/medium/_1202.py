
from collections import defaultdict

class Solution:
    def smallestStringWithSwaps(
            self,
                    s: str,
                            pairs: list[list[int]]
                                ) -> str:

                                        n = len(s)
                                                parent = list(range(n))
                                                        size = [1] * n

                                                                def find(x):
                                                                            if parent[x] != x:
                                                                                            parent[x] = find(parent[x])
                                                                                                        return parent[x]

                                                                                                                def union(a, b):
                                                                                                                            ra = find(a)
                                                                                                                                        rb = find(b)

                                                                                                                                                    if ra == rb:
                                                                                                                                                                    return

                                                                                                                                                                                if size[ra] < size[rb]:
                                                                                                                                                                                                ra, rb = rb, ra

                                                                                                                                                                                                            parent[rb] = ra
                                                                                                                                                                                                                        size[ra] += size[rb]

                                                                                                                                                                                                                                # Build connected components.
                                                                                                                                                                                                                                        for a, b in pairs:
                                                                                                                                                                                                                                                    union(a, b)

                                                                                                                                                                                                                                                            # Group characters by component.
                                                                                                                                                                                                                                                                    groups = defaultdict(list)

                                                                                                                                                                                                                                                                            for i, char in enumerate(s):
                                                                                                                                                                                                                                                                                        groups[find(i)].append(char)

                                                                                                                                                                                                                                                                                                # Sort each component in descending order.
                                                                                                                                                                                                                                                                                                        for root in groups:
                                                                                                                                                                                                                                                                                                                    groups[root].sort(reverse=True)

                                                                                                                                                                                                                                                                                                                            # Assign the smallest available character.
                                                                                                                                                                                                                                                                                                                                    result = []

                                                                                                                                                                                                                                                                                                                                            for i in range(n):
                                                                                                                                                                                                                                                                                                                                                        result.append(groups[find(i)].pop())

                                                                                                                                                                                                                                                                                                                                                                return "".join(result)
                                                                                                                                                                                                                                                                                                                                                                