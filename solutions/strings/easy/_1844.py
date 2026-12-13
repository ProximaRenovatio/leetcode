
class Solution:
    def replaceDigits(self, s: str) -> str:
            chars = list(s)

                    for i in range(1, len(chars), 2):
                                # Shift the previous character by the digit value
                                            shift = int(chars[i])
                                                        chars[i] = chr(ord(chars[i - 1]) + shift)

                                                                return "".join(chars)
                                                                