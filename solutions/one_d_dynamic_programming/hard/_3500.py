
class Solution:
    def minimumCost(
            self,
                    nums: list[int],
                            cost: list[int],
                                    k: int
                                        ) -> int:
                                                n = len(nums)

                                                        # Build prefix sums
                                                                prefix_nums = [0] * (n + 1)
                                                                        prefix_cost = [0] * (n + 1)

                                                                                for i in range(n):
                                                                                            prefix_nums[i + 1] = prefix_nums[i] + nums[i]
                                                                                                        prefix_cost[i + 1] = prefix_cost[i] + cost[i]

                                                                                                                # dp[i] = minimum cost to divide nums[i:]
                                                                                                                        dp = [0] * (n + 1)

                                                                                                                                # Process suffixes from right to left
                                                                                                                                        for i in range(n - 1, -1, -1):
                                                                                                                                                    min_cost = float("inf")

                                                                                                                                                                # Try every possible ending position
                                                                                                                                                                            for j in range(i, n):
                                                                                                                                                                                            segment_cost = (
                                                                                                                                                                                                                prefix_nums[j + 1]
                                                                                                                                                                                                                                    * (prefix_cost[j + 1] - prefix_cost[i])
                                                                                                                                                                                                                                                    )

                                                                                                                                                                                                                                                                    total = segment_cost + dp[j + 1]
                                                                                                                                                                                                                                                                                    min_cost = min(min_cost, total)

                                                                                                                                                                                                                                                                                                # Add the contribution of k
                                                                                                                                                                                                                                                                                                            suffix_cost = prefix_cost[n] - prefix_cost[i]
                                                                                                                                                                                                                                                                                                                        dp[i] = min_cost + k * suffix_cost

                                                                                                                                                                                                                                                                                                                                return dp[0]
                                                                                                                                                                                                                                                                                                                                