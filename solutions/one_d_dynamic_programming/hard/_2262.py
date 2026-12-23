
class Solution:
    def appealSum(self, s: str) -> int:
            last = [-1] * 26
                    current = 0
                            answer = 0

                                    for i, char in enumerate(s):
                                                idx = ord(char) - ord('a')

                                                            # Count substrings that gain a new distinct character
                                                                        current += i - last[idx]

                                                                                    # Add the appeal of all substrings ending here
                                                                                                answer += current

                                                                                                            # Update the last occurrence
                                                                                                                        last[idx] = i

                                                                                                                                return answer
                                                                                                                                