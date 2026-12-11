from solutions.greedy.medium._3983_can_make_subsequence import Solution

def test_canMakeSubsequence():
    solution = Solution()

    assert solution.canMakeSubsequence("cat", "chat") == True
    assert solution.canMakeSubsequence("plane", "apple") == False