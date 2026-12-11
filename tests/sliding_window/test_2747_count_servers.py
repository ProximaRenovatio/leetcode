from solutions.sliding_window.medium._2747_count_servers import Solution

def test_countServers():
    solution = Solution()

    assert solution.countServers(3, [[1,3],[2,6],[1,5]], 5, [10, 11]) == [1, 2]
    assert solution.countServers(3, [[2,4],[2,1],[1,2],[3,1]], 2, [3, 4]) == [0, 1]
