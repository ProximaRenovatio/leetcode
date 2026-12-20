
class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
            n = len(nums)
                    answer = 0

                            for i in range(n):
                                        current_min = nums[i]
                                                    current_max = nums[i]

                                                                for j in range(i, n):
                                                                                current_min = min(current_min, nums[j])
                                                                                                current_max = max(current_max, nums[j])

                                                                                                                answer += current_max - current_min

                                                                                                                        return answer
                                                                                                                        