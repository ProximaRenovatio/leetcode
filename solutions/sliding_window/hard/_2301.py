
class Solution:
    def matchReplacement(
            self,
                    s: str,
                            sub: str,
                                    mappings: list[list[str]]
                                        ) -> bool:

                                                # allowed[a][b] means a can be replaced with b.
                                                        allowed = [[False] * 128 for _ in range(128)]

                                                                for old, new in mappings:
                                                                            allowed[ord(old)][ord(new)] = True

                                                                                    m = len(sub)

                                                                                            # Try every possible window.
                                                                                                    for i in range(len(s) - m + 1):
                                                                                                                valid = True

                                                                                                                            for j in range(m):
                                                                                                                                            source = sub[j]
                                                                                                                                                            target = s[i + j]

                                                                                                                                                                            if source != target and not allowed[ord(source)][ord(target)]:
                                                                                                                                                                                                valid = False
                                                                                                                                                                                                                    break

                                                                                                                                                                                                                                if valid:
                                                                                                                                                                                                                                                return True

                                                                                                                                                                                                                                                        return False
                                                                                                                                                                                                                                                        