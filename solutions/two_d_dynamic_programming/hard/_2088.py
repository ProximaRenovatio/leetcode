
class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
            rows, cols = len(grid), len(grid[0])

                    def count(grid):
                                dp = [row[:] for row in grid]
                                            total = 0

                                                        # Process from bottom to top
                                                                    for r in range(rows - 2, -1, -1):
                                                                                    for c in range(1, cols - 1):
                                                                                                        if dp[r][c] == 1:
                                                                                                                                dp[r][c] = 1 + min(
                                                                                                                                                            dp[r + 1][c - 1],
                                                                                                                                                                                        dp[r + 1][c],
                                                                                                                                                                                                                    dp[r + 1][c + 1]
                                                                                                                                                                                                                                            )
                                                                                                                                                                                                                                                                    total += dp[r][c] - 1

                                                                                                                                                                                                                                                                                return total

                                                                                                                                                                                                                                                                                        # Count normal pyramids
                                                                                                                                                                                                                                                                                                answer = count(grid)

                                                                                                                                                                                                                                                                                                        # Count inverse pyramids
                                                                                                                                                                                                                                                                                                                answer += count(grid[::-1])

                                                                                                                                                                                                                                                                                                                        return answer
                                                                                                                                                                                                                                                                                                                        