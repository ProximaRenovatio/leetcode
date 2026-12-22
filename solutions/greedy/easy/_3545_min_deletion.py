from collections import Counter

class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        frequencies = sorted(Counter(s).values())

        # Number of distinct characters to remove
        remove_count = max(0, len(frequencies) - k)

        # Remove the least frequent characters
        return sum(frequencies[:remove_count])
