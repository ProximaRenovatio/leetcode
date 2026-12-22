from solutions.greedy.easy._3545_min_deletion import Solution

def test_min_deletion():
    solution = Solution()

    assert solution.minDeletion("abc", 2) == 1
    assert solution.minDeletion("aabb", 2) == 0
    assert solution.minDeletion("yyyzz", 1) == 2
