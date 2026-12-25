
class Solution:
    def flipLights(self, n: int, presses: int) -> int:
            # Only the first 6 bulbs are needed
                    n = min(n, 6)

                            # Bitmasks for the four buttons
                                    buttons = [
                                                0b111111,  # Flip all bulbs
                                                            0b010101,  # Flip even-indexed bulbs
                                                                        0b101010,  # Flip odd-indexed bulbs
                                                                                    0b100100   # Flip bulbs at positions 1, 4, 7, ...
                                                                                            ]

                                                                                                    states = set()

                                                                                                            # Enumerate all combinations of button presses
                                                                                                                    for mask in range(16):
                                                                                                                                count = mask.bit_count()

                                                                                                                                            # Check whether this combination is reachable
                                                                                                                                                        if count <= presses and count % 2 == presses % 2:
                                                                                                                                                                        state = 0

                                                                                                                                                                                        for j in range(4):
                                                                                                                                                                                                            if (mask >> j) & 1:
                                                                                                                                                                                                                                    state ^= buttons[j]

                                                                                                                                                                                                                                                    # Keep only the first n bulbs
                                                                                                                                                                                                                                                                    state >>= (6 - n)

                                                                                                                                                                                                                                                                                    states.add(state)

                                                                                                                                                                                                                                                                                            return len(states)
                                                                                                                                                                                                                                                                                            