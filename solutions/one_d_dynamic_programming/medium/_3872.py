
class Solution:
    def longestArithmetic(self, nums: list[int]) -> int:
            n = len(nums)

                    left = [1] * n
                            right = [1] * n

                                    # Longest arithmetic subarray ending at each index
                                            for i in range(1, n):
                                                        left[i] = 2

                                                                    if i >= 2 and nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                                                                                    left[i] = left[i - 1] + 1

                                                                                            # Longest arithmetic subarray starting at each index
                                                                                                    for i in range(n - 2, -1, -1):
                                                                                                                right[i] = 2

                                                                                                                            if i + 2 < n and nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]:
                                                                                                                                            right[i] = right[i + 1] + 1

                                                                                                                                                    # Consider the case without replacement
                                                                                                                                                            answer = max(max(left), max(right))

                                                                                                                                                                    for i in range(n):
                                                                                                                                                                                # Extend the arithmetic sequence from the left
                                                                                                                                                                                            if i > 0:
                                                                                                                                                                                                            answer = max(answer, left[i - 1] + 1)

                                                                                                                                                                                                                        # Extend the arithmetic sequence from the right
                                                                                                                                                                                                                                    if i + 1 < n:
                                                                                                                                                                                                                                                    answer = max(answer, right[i + 1] + 1)

                                                                                                                                                                                                                                                                # Try to connect both sides through the replaced element
                                                                                                                                                                                                                                                                            if 0 < i < n - 1:
                                                                                                                                                                                                                                                                                            total = nums[i - 1] + nums[i + 1]

                                                                                                                                                                                                                                                                                                            if total % 2 == 0:
                                                                                                                                                                                                                                                                                                                                x = total // 2
                                                                                                                                                                                                                                                                                                                                                    d = x - nums[i - 1]

                                                                                                                                                                                                                                                                                                                                                                        l = 1
                                                                                                                                                                                                                                                                                                                                                                                            r = 1

                                                                                                                                                                                                                                                                                                                                                                                                                # Extend further to the left
                                                                                                                                                                                                                                                                                                                                                                                                                                    if i >= 2 and nums[i - 1] - nums[i - 2] == d:
                                                                                                                                                                                                                                                                                                                                                                                                                                                            l = left[i - 1]

                                                                                                                                                                                                                                                                                                                                                                                                                                                                                # Extend further to the right
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    if i + 2 < n and nums[i + 2] - nums[i + 1] == d:
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            r = right[i + 1]

                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                answer = max(answer, l + 1 + r)

                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        return answer
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        