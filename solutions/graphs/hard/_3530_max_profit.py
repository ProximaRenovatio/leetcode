
class Solution:
    def maxProfit(self, n: int, edges: list[list[int]], score: list[int]) -> int:
            size = 1 << n

                    # Build prerequisite masks
                            pre = [0] * n

                                    for u, v in edges:
                                                pre[v] |= 1 << u

                                                        # dp[mask] = maximum profit for the processed nodes
                                                                dp = [-1] * size
                                                                        dp[0] = 0

                                                                                for mask in range(size):
                                                                                            if dp[mask] == -1:
                                                                                                            continue

                                                                                                                        # Current position is the number of processed nodes + 1
                                                                                                                                    position = mask.bit_count() + 1

                                                                                                                                                for v in range(n):
                                                                                                                                                                bit = 1 << v

                                                                                                                                                                                # Skip already processed nodes
                                                                                                                                                                                                if mask & bit:
                                                                                                                                                                                                                    continue

                                                                                                                                                                                                                                    # All prerequisites must be processed
                                                                                                                                                                                                                                                    if (mask & pre[v]) != pre[v]:
                                                                                                                                                                                                                                                                        continue

                                                                                                                                                                                                                                                                                        new_mask = mask | bit
                                                                                                                                                                                                                                                                                                        profit = dp[mask] + score[v] * position

                                                                                                                                                                                                                                                                                                                        dp[new_mask] = max(dp[new_mask], profit)

                                                                                                                                                                                                                                                                                                                                return dp[size - 1]
                                                                                                                                                                                                                                                                                                                                