
class Solution:
    def minimumBuckets(self, street: str) -> int:
            street = list(street)
                    n = len(street)
                            buckets = 0

                                    for i in range(n):
                                                if street[i] != 'H':
                                                                continue

                                                                            # This house is already served.
                                                                                        if i > 0 and street[i - 1] == 'B':
                                                                                                        continue

                                                                                                                    # Prefer placing a bucket on the right.
                                                                                                                                if i + 1 < n and street[i + 1] == '.':
                                                                                                                                                street[i + 1] = 'B'
                                                                                                                                                                buckets += 1

                                                                                                                                                                            # Otherwise, try placing it on the left.
                                                                                                                                                                                        elif i > 0 and street[i - 1] == '.':
                                                                                                                                                                                                        street[i - 1] = 'B'
                                                                                                                                                                                                                        buckets += 1

                                                                                                                                                                                                                                    # No valid position is available.
                                                                                                                                                                                                                                                else:
                                                                                                                                                                                                                                                                return -1

                                                                                                                                                                                                                                                                        return buckets
                                                                                                                                                                                                                                                                        