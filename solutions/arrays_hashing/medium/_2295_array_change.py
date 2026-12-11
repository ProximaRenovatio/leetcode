
class Solution:
    def arrayChange(
        self,
        nums: list[int],
        operations: list[list[int]]
    ) -> list[int]:

        # Map each value to its index.
        positions = {
            num: i for i, num in enumerate(nums)
        }

        # Apply replacements.
        for x, y in operations:
            idx = positions[x]

            nums[idx] = y

            del positions[x]
            positions[y] = idx

        return nums
