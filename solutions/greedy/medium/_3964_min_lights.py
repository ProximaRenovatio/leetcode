
class Solution:
    def minLights(self, lights: list[int]) -> int:
            n = len(lights)
                    diff = [0] * (n + 1)

                            # Mark the coverage of all existing bulbs
                                    for i, v in enumerate(lights):
                                                if v > 0:
                                                                left = max(0, i - v)
                                                                                right = min(n - 1, i + v)

                                                                                                diff[left] += 1
                                                                                                                diff[right + 1] -= 1

                                                                                                                        ans = 0
                                                                                                                                active = 0

                                                                                                                                        # Scan the road from left to right
                                                                                                                                                for i in range(n):
                                                                                                                                                            active += diff[i]

                                                                                                                                                                        if active == 0:
                                                                                                                                                                                        # Install a new bulb at the current position
                                                                                                                                                                                                        ans += 1
                                                                                                                                                                                                                        active += 1

                                                                                                                                                                                                                                        # Its coverage ends after position i + 2
                                                                                                                                                                                                                                                        diff[min(i + 3, n)] -= 1

                                                                                                                                                                                                                                                                return ans
                                                                                                                                                                                                                                                                