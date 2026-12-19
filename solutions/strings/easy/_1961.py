
class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
            i = 0

                    for word in words:
                                for char in word:
                                                # Check that we haven't exceeded s
                                                                if i == len(s) or s[i] != char:
                                                                                    return False

                                                                                                    i += 1

                                                                                                                # A match is valid only at a word boundary
                                                                                                                            if i == len(s):
                                                                                                                                            return True

                                                                                                                                                    return False
                                                                                                                                                    