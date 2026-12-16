
class Solution:
    def longestSubarray(self, nums: list[int]) -> int:
            n = len(nums)

                    left = [1] * n
                            right = [1] * n

                                    # Longest non-decreasing subarray ending at each index
                                            for i in range(1, n):
                                                        if nums[i] >= nums[i - 1]:
                                                                        left[i] = left[i - 1] + 1

                                                                                # Longest non-decreasing subarray starting at each index
                                                                                        for i in range(n - 2, -1, -1):
                                                                                                    if nums[i] <= nums[i + 1]:
                                                                                                                    right[i] = right[i + 1] + 1

                                                                                                                            # We can always extend the longest existing subarray by one,
                                                                                                                                    # unless it already covers the entire array
                                                                                                                                            answer = min(n, max(left) + 1)

                                                                                                                                                    # Try replacing each internal element
                                                                                                                                                            for i in range(1, n - 1):
                                                                                                                                                                        if nums[i - 1] <= nums[i + 1]:
                                                                                                                                                                                        length = left[i - 1] + 1 + right[i + 1]
                                                                                                                                                                                                        answer = max(answer, length)

                                                                                                                                                                                                                return answer
                                                                                                                                                                                                                