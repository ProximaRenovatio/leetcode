from solutions.arrays_hashing.medium._2295_array_change import Solution

def test_arrayChange():
    solution = Solution()

    assert solution.arrayChange([1,2,4,6], [[1,3],[4,7],[6,1]]) == [3,2,7,1]
    assert solution.arrayChange([1,2], [[1,3],[2,1],[3,2]]) == [2,1]