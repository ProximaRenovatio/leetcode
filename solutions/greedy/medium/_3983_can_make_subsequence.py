
class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        if len(s) > len(t):
            return False

        i = 0  # Matched characters without replacement
        j = 0  # Matched characters with at most one replacement

        for char in t:
            # Try to match the next character using the current state
            if j < len(s) and s[j] == char:
                j += 1

            # Use the replacement if needed
            j = max(j, i + 1)

            # Match without using the replacement
            if i < len(s) and s[i] == char:
                i += 1

        return j >= len(s)