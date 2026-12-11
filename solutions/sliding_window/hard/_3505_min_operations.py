import heapq
from collections import defaultdict

class Solution:
    def minOperations(self, nums: list[int], x: int, k: int) -> int:
        n = len(nums)

        lower = []  # Max heap (stored as negatives)
        upper = []  # Min heap

        delayed = defaultdict(int)

        size_lower = 0
        size_upper = 0
        sum_lower = 0
        sum_upper = 0

        def prune(heap, is_lower):
            while heap:
                value = -heap[0] if is_lower else heap[0]

                if delayed[value] == 0:
                    break

                delayed[value] -= 1
                if delayed[value] == 0:
                    del delayed[value]

                heapq.heappop(heap)

        def rebalance():
            nonlocal size_lower, size_upper
            nonlocal sum_lower, sum_upper

            prune(lower, True)
            prune(upper, False)

            while size_lower > size_upper + 1:
                value = -heapq.heappop(lower)
                heapq.heappush(upper, value)

                size_lower -= 1
                size_upper += 1

                sum_lower -= value
                sum_upper += value

                prune(lower, True)

            while size_lower < size_upper:
                value = heapq.heappop(upper)
                heapq.heappush(lower, -value)

                size_lower += 1
                size_upper -= 1

                sum_lower += value
                sum_upper -= value

                prune(upper, False)

        def add(value):
            nonlocal size_lower, size_upper
            nonlocal sum_lower, sum_upper

            prune(lower, True)

            if not lower or value <= -lower[0]:
                heapq.heappush(lower, -value)
                size_lower += 1
                sum_lower += value
            else:
                heapq.heappush(upper, value)
                size_upper += 1
                sum_upper += value

            rebalance()

        def remove(value):
            nonlocal size_lower, size_upper
            nonlocal sum_lower, sum_upper

            prune(lower, True)

            delayed[value] += 1

            if value <= -lower[0]:
                size_lower -= 1
                sum_lower -= value

                if value == -lower[0]:
                    prune(lower, True)
            else:
                size_upper -= 1
                sum_upper -= value

                if upper and value == upper[0]:
                    prune(upper, False)

            rebalance()

        def get_cost():
            median = -lower[0]

            left_cost = median * size_lower - sum_lower
            right_cost = sum_upper - median * size_upper

            return left_cost + right_cost

        # Calculate the cost of every window of length x
        costs = []

        for i in range(x):
            add(nums[i])

        costs.append(get_cost())

        for i in range(x, n):
            remove(nums[i - x])
            add(nums[i])

            costs.append(get_cost())

        # DP: choose k non-overlapping windows
        inf = float("inf")
        prev = [0] * (n + 1)

        for count in range(1, k + 1):
            curr = [inf] * (n + 1)

            for i in range(x, n + 1):
                # Skip the current element
                curr[i] = curr[i - 1]

                # Select a window ending at index i - 1
                start = i - x
                curr[i] = min(
                    curr[i],
                    prev[start] + costs[start]
                )

            prev = curr

        return prev[n]